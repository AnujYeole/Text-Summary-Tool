import os

from dotenv import load_dotenv
from psycopg_pool import ConnectionPool

load_dotenv()


class DatabaseConfig:

    HOST = os.getenv("DB_HOST", "localhost")
    PORT = int(os.getenv("DB_PORT", "5432"))
    DBNAME = os.getenv("DB_NAME", "ai_backend")
    USER = os.getenv("DB_USER", "postgres")
    PASSWORD = os.getenv("DB_PASSWORD")

    pool: ConnectionPool | None = None

    @classmethod
    def initialize_pool(cls):
        if not cls.PASSWORD:
            raise RuntimeError(
                "DB_PASSWORD is not set. Add it to the .env file."
            )

        cls.pool = ConnectionPool(
            conninfo=(
                f"host={cls.HOST} "
                f"port={cls.PORT} "
                f"dbname={cls.DBNAME} "
                f"user={cls.USER} "
                f"password={cls.PASSWORD}"
            ),
            min_size=2,
            max_size=10,
        )

    @classmethod
    def get_db(cls):
        if cls.pool is None:
            raise RuntimeError("Database pool has not been initialized.")

        with cls.pool.connection() as connection:
            yield connection

    @classmethod
    def close_pool(cls):
        if cls.pool:
            cls.pool.close()