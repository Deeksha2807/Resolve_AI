import logging
from uuid import UUID
from datetime import datetime, timezone
from backend.config.database import SessionLocal
from backend.config.settings import settings
from backend.models.complaint import Complaint
from backend.ai.classifier import ComplaintClassifier
from backend.ai.summarizer import ComplaintSummarizer

logger = logging.getLogger(__name__)

async def process_all_ai_features(complaint_id: UUID, title: str, description: str):
    db = SessionLocal()
    try:
        classifier = ComplaintClassifier()
        summarizer = ComplaintSummarizer()
        
        # Run AI Modules
        # We can run these concurrently for performance in the future
        # using asyncio.gather, but for now we do them sequentially
        classification_result = await classifier.classify(title, description)
        summary = await summarizer.summarize(title, description)

        complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
        if not complaint:
            logger.warning(f"Complaint {complaint_id} not found during AI pipeline execution.")
            return

        # 1. Apply Classification Result
        if classification_result:
            if classification_result.confidence_score < settings.AI_CONFIDENCE_THRESHOLD:
                complaint.predicted_category = "Other"
                complaint.needs_review = True
            else:
                complaint.predicted_category = classification_result.predicted_category
                complaint.needs_review = False
                
            complaint.confidence_score = classification_result.confidence_score
            complaint.ai_model = classification_result.model_name
            complaint.ai_provider = classification_result.provider
            complaint.ai_processing_time = classification_result.processing_time
            complaint.ai_processed_at = datetime.now(timezone.utc)
        
        # 2. Apply Summary Result
        if summary:
            complaint.summary = summary
        # 3. Duplicate Detection (Embeddings & Semantic Search)
        try:
            from backend.ai.duplicate_detector import DuplicateDetector
            duplicate_detector = DuplicateDetector()
            # Only generate embedding if it doesn't exist (e.g. on creation or edit)
            if complaint.embedding is None:
                embedding = await duplicate_detector.generate_embedding(title, description)
                complaint.embedding = embedding
            
            if complaint.embedding is not None:
                suggestions = duplicate_detector.find_and_store_duplicates(db, complaint.id, complaint.embedding)
                if suggestions:
                    logger.info(f"Found {len(suggestions)} duplicate suggestions for complaint {complaint_id}.")
        except Exception as dup_err:
            logger.error(f"Duplicate detection failed for complaint {complaint_id}: {dup_err}")

        # 4. Sentiment Analysis
        try:
            from backend.ai.sentiment import ComplaintSentimentAnalyzer
            sentiment_analyzer = ComplaintSentimentAnalyzer()
            if complaint.sentiment is None:
                sentiment_result = await sentiment_analyzer.analyze(title, description)
                if sentiment_result:
                    complaint.sentiment = sentiment_result.sentiment
                    complaint.urgency_score = sentiment_result.urgency_score
                    complaint.sentiment_confidence = sentiment_result.confidence
                    complaint.sentiment_processed_at = datetime.now(timezone.utc)
                    logger.info(f"Sentiment analysis completed for complaint {complaint_id}: {complaint.sentiment} ({complaint.urgency_score})")
        except Exception as sent_err:
            logger.error(f"Sentiment analysis failed for complaint {complaint_id}: {sent_err}")

        # 5. Priority Prediction
        try:
            from backend.ai.priority_predictor import ComplaintPriorityPredictor
            priority_predictor = ComplaintPriorityPredictor()
            if complaint.predicted_priority is None:
                priority_result = await priority_predictor.predict(complaint)
                if priority_result:
                    complaint.predicted_priority = priority_result.predicted_priority
                    complaint.priority_score = priority_result.priority_score
                    complaint.priority_confidence = priority_result.confidence
                    complaint.priority_reason = priority_result.reason
                    logger.info(f"Priority prediction completed for complaint {complaint_id}: {complaint.predicted_priority}")
        except Exception as prio_err:
            logger.error(f"Priority prediction failed for complaint {complaint_id}: {prio_err}")

        # 6. Resolution Time Prediction
        try:
            from backend.ai.resolution_predictor import ResolutionTimePredictor
            res_predictor = ResolutionTimePredictor()
            if complaint.predicted_resolution_time is None:
                res_result = await res_predictor.predict(complaint)
                if res_result:
                    complaint.predicted_resolution_time = res_result.estimated_resolution_time
                    # Use string parsing for datetime, or assume ISO string
                    complaint.predicted_completion_time = datetime.fromisoformat(res_result.estimated_completion)
                    complaint.resolution_confidence = res_result.confidence
                    complaint.resolution_reason = res_result.reason
                    logger.info(f"Resolution prediction completed for complaint {complaint_id}: {complaint.predicted_resolution_time}h")
        except Exception as res_err:
            logger.error(f"Resolution prediction failed for complaint {complaint_id}: {res_err}")

        db.commit()
        logger.info(f"AI Pipeline completed for complaint {complaint_id}.")

    except Exception as e:
        logger.error(f"AI Pipeline completely failed for complaint {complaint_id}: {e}")
        # Best effort fallback
        complaint = db.query(Complaint).filter(Complaint.id == complaint_id).first()
        if complaint:
            if not complaint.predicted_category:
                complaint.predicted_category = "Other"
                complaint.confidence_score = 0.0
                complaint.needs_review = True
            db.commit()
    finally:
        db.close()
