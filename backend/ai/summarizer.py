import logging
from backend.ai.providers.factory import get_ai_provider
from backend.ai.utils import log_ai_execution

logger = logging.getLogger(__name__)

class ComplaintSummarizer:
    def __init__(self):
        self.provider = get_ai_provider()

    @log_ai_execution("summarizer")
    async def _do_summarize(self, title: str, description: str) -> tuple[str, float]:
        prompt = (
            f"Please provide a concise, one-sentence summary of the following complaint.\n"
            f"Title: {title}\n"
            f"Description: {description}"
        )
        summary = await self.provider.generate_text(prompt)
        return summary

    async def summarize(self, title: str, description: str) -> str | None:
        try:
            summary, _ = await self._do_summarize(title, description)
            return summary
        except Exception as e:
            logger.error(f"Summarization completely failed: {e}")
            return None
