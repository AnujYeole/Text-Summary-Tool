from models import DocumentCreate, Document


class DocumentService:
    def __init__(self, repository):
        self.repository = repository

    def create_document(self, document: DocumentCreate) -> Document:
        existing_document=self.repository.get_document_by_title(document.title)
        if existing_document:
            raise ValueError("Document with this title already exists.")
        return self.repository.create_document(document)
    def get_documents(self)->list[Document]:
        return self.repository.get_all_documents()
    
