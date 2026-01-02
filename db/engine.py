from sqlalchemy import create_engine

DATABASE_URL = "postgresql+psycopg://myuser:mypassword@localhost:5432/mydb"

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)