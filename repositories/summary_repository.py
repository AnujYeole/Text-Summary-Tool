from models import SummaryRecord


class SummaryRepository:

    def __init__(self, connection):
        self.connection = connection

    def create_summary(
        self,
        original_text: str,
        summary: str,
        model_name: str,
    ) -> SummaryRecord:

        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO summaries (
                    original_text,
                    summary,
                    model_name
                )
                VALUES (%s, %s, %s)
                RETURNING id, original_text, summary,
                          model_name, created_at
                """,
                (original_text, summary, model_name),
            )

            row = cursor.fetchone()

        return SummaryRecord(id=row[0], original_text=row[1], summary=row[2], model_name=row[3], created_at=row[4])
    
    def get_all_summaries(self, limit: int, offset: int) -> list[SummaryRecord]:
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT id, original_text, summary, model_name, created_at
                FROM summaries
                ORDER BY id
                LIMIT %s OFFSET %s
                """,
                (limit, offset),
            )
            rows = cursor.fetchall()

        return [SummaryRecord(id=row[0], original_text=row[1], summary=row[2], model_name=row[3], created_at=row[4]) for row in rows]

    # 1. Execute SELECT query
    # 2. Fetch all rows
    # 3. Convert each row into SummaryRecord
    # 4. Return the list