from abc import ABC, abstractmethod

class BaseAIProvider(ABC):
    @property
    @abstractmethod
    def provider_name(self) -> str:
        pass
        
    @property
    @abstractmethod
    def model_name(self) -> str:
        pass

    @abstractmethod
    async def generate_text(self, prompt: str, system_prompt: str | None = None) -> str:
        """Generates text from the LLM based on the prompt."""
        pass
        
    @abstractmethod
    async def classify_text(self, text: str, categories: list[str]) -> tuple[str, float]:
        """Returns a predicted category and confidence score."""
        pass
        
    @abstractmethod
    async def embed_text(self, text: str) -> list[float]:
        """Returns a vector embedding for the text."""
        pass

    @abstractmethod
    async def analyze_sentiment(self, text: str) -> dict:
        """Returns a dict with sentiment, urgency_score, and confidence."""
        pass

    @abstractmethod
    async def predict_priority(self, complaint_data: dict, levels: list[str]) -> dict:
        """Returns a dict with predicted_priority, priority_score, confidence, and reason."""
        pass

    @abstractmethod
    async def generate_recommendation_reason(self, complaint_data: dict, technician_data: dict) -> dict:
        """Returns a dict with reason and confidence for the recommendation."""
        pass

    @abstractmethod
    async def predict_resolution_time(self, complaint_data: dict) -> dict:
        """Returns a dict with estimated_resolution_time (hours), confidence, and reason."""
        pass
