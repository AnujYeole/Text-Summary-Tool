from models import Document, DocumentCreate


class DocumentRepository:
    def __init__(self, connection):
        self.connection = connection
        
    def get_all_documents(self)->list[Document]:
        with self.connection as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM documents")
                rows = cursor.fetchall()
        return [Document(id=row[0], title=row[1], category=row[2], pages=row[3]) for row in rows]

    def get_document_by_id(self, document_id: int) -> Document | None:
        with self.connection as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM documents WHERE id = %s", (document_id,))
                row = cursor.fetchone()
                if not row:
                    return None
                return Document(id=row[0], title=row[1], category=row[2], pages=row[3])

    def create_document(self, document: DocumentCreate) -> Document:
        with self.connection as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO documents (title, category, pages) VALUES (%s, %s, %s) RETURNING id",
                    (document.title, document.category, document.pages),
                )
                document_id = cursor.fetchone()[0]
            return Document(
                id=document_id,
                title=document.title,
                category=document.category,
                pages=document.pages,
            )

    def get_document_by_title(self, title: str) -> Document | None:
        with self.connection as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM documents WHERE title = %s", (title,))
                row = cursor.fetchone()
            if not row:
                return None
            return Document(id=row[0], title=row[1], category=row[2], pages=row[3])
