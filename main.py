from asyncio.log import logger
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Depends, Query
from openai import OpenAIError
from psycopg.errors import UniqueViolation
from config.database import DatabaseConfig
from repositories.document_repository import DocumentRepository
from models import Document, DocumentCreate, SummarizeRequest, SummarizeResponse
from repositories.summary_repository import SummaryRepository
from services.ai_service import AIService
from services.document_service import DocumentService
from services.summary_service import SummaryService




@asynccontextmanager
async def lifespan(app: FastAPI):

    # Application startup
    DatabaseConfig.initialize_pool()

    yield

    # Application shutdown
    DatabaseConfig.close_pool()


app = FastAPI(lifespan=lifespan)


def get_document_repository(
    connection=Depends(DatabaseConfig.get_db),
) -> DocumentRepository:
    return DocumentRepository(connection)


def get_document_service(
    repository: DocumentRepository = Depends(get_document_repository),
) -> DocumentService:
    return DocumentService(repository)


@app.get("/get_all_documents", response_model=list[Document])
def get_documents(service: DocumentService = Depends(get_document_service)) -> list[Document]:
    return service.get_documents()


@app.post("/document", response_model=Document)
def create_document(
    document: DocumentCreate, service: DocumentService = Depends(get_document_service)
) -> Document:

    try:
        return service.create_document(document)
    except UniqueViolation:
        raise HTTPException(
            status_code=400, detail="Document with this title already exists"
        )
        
@app.post("/summarize", response_model=SummarizeResponse)
def summarize_text(
    req: SummarizeRequest,
    connection = Depends(DatabaseConfig.get_db),
):
    repository = SummaryRepository(connection)
    ai_service = AIService()

    service = SummaryService(
        ai_service=ai_service,
        repository=repository,
    )

    record = service.create_summary(req.text)

    return SummarizeResponse(
        answer=record.summary
    )

@app.get("/summaries", response_model=list[SummarizeResponse])
def get_all_summaries(
    limit: int = Query(default=10, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    connection = Depends(DatabaseConfig.get_db),
):
    repository = SummaryRepository(connection)

    service = SummaryService(
        repository=repository,
    )

    records = service.get_all_summaries(limit=limit, offset=offset)

    return [SummarizeResponse(answer=record.summary, input=record.original_text) for record in records]


