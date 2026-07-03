import random
import asyncio
from backend.ai.providers.base import BaseAIProvider

class MockProvider(BaseAIProvider):
    def __init__(self):
        self._provider_name = "mock"
        self._model_name = "mock-llm-v1"

    @property
    def provider_name(self) -> str:
        return self._provider_name

    @property
    def model_name(self) -> str:
        return self._model_name

    async def generate_text(self, prompt: str, system_prompt: str | None = None) -> str:
        await asyncio.sleep(0.5)
        # Extract a bit of context from the prompt to mock a smart summary
        lines = prompt.splitlines()
        summary = "User reported an issue that requires attention. "
        for line in lines:
            if "Title:" in line:
                summary += f"The issue concerns: {line.replace('Title:', '').strip()}. "
        summary += "Maintenance team is advised to check the systems."
        return summary

    async def classify_text(self, text: str, categories: list[str]) -> tuple[str, float]:
        await asyncio.sleep(0.5)
        text_lower = text.lower()
        if "network" in text_lower or "wifi" in text_lower or "internet" in text_lower:
            return "Network", 0.95
        if "power" in text_lower or "electricity" in text_lower:
            return "Electrical", 0.88
            
        return random.choice(categories), round(random.uniform(0.5, 0.99), 2)

    async def embed_text(self, text: str) -> list[float]:
        # Return a normalized random vector
        import math
        vec = [random.uniform(-1, 1) for _ in range(768)]
        norm = math.sqrt(sum(v*v for v in vec))
        return [v/norm for v in vec]

    async def analyze_sentiment(self, text: str) -> dict:
        text_lower = text.lower()
        if "angry" in text_lower or "furious" in text_lower or "unacceptable" in text_lower:
            return {"sentiment": "Negative", "urgency_score": 85.0, "confidence": 0.95}
        if "please" in text_lower or "thank you" in text_lower:
            return {"sentiment": "Positive", "urgency_score": 15.0, "confidence": 0.88}
            
        return {
            "sentiment": random.choice(["Positive", "Neutral", "Negative"]),
            "urgency_score": round(random.uniform(0.0, 100.0), 1),
            "confidence": round(random.uniform(0.7, 0.99), 2)
        }

    async def predict_priority(self, complaint_data: dict, levels: list[str]) -> dict:
        urgency = complaint_data.get("urgency_score", 50.0)
        if urgency > 80:
            priority = "P1 - Critical"
        elif urgency > 60:
            priority = "P2 - High"
        elif urgency > 30:
            priority = "P3 - Normal"
        else:
            priority = "P4 - Low"
            
        return {
            "predicted_priority": priority,
            "priority_score": urgency,
            "confidence": round(random.uniform(0.8, 0.99), 2),
            "reason": "Derived from urgency score and multiple duplicate factors."
        }

    async def generate_recommendation_reason(self, complaint_data: dict, technician_data: dict) -> dict:
        return {
            "reason": f"Technician {technician_data.get('name')} is highly skilled in {complaint_data.get('category')} and currently has low active workload.",
            "confidence": round(random.uniform(0.85, 0.99), 2)
        }

    async def predict_resolution_time(self, complaint_data: dict) -> dict:
        # Base hours on priority
        base_hours = {
            "P1 - Critical": 4.0,
            "P2 - High": 12.0,
            "P3 - Normal": 24.0,
            "P4 - Low": 48.0
        }.get(complaint_data.get("priority"), 24.0)
        
        return {
            "estimated_resolution_time": round(base_hours * random.uniform(0.8, 1.2), 1),
            "confidence": round(random.uniform(0.8, 0.95), 2),
            "reason": f"Standard {complaint_data.get('priority')} resolution window adjusted for current workload."
        }
