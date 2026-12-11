from models import SummaryRecord



class SummaryService:

    def __init__(self, repository, ai_service=None):
        self.ai_service = ai_service
        self.repository = repository

    def create_summary(self, text: str) -> SummaryRecord:
        summary = self.ai_service.summarize(text)

        model_name = self.ai_service.model

        return self.repository.create_summary(
            original_text=text,
            summary=summary,
            model_name=model_name,
        )
    
    def get_all_summaries(self, limit: int, offset: int) -> list[SummaryRecord]:
        return self.repository.get_all_summaries(limit=limit, offset=offset)
