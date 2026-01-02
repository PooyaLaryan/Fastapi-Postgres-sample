from sqlalchemy import select, insert
from db.tables import trained_image
from sqlalchemy.engine import Engine


class TrainedImageRepository:
    def __init__(self, engine: Engine):
        self.engine = engine

    def insert(self, image_name: str) -> int:
        stmt = (
            insert(trained_image)
            .values(image_name=image_name)
            .returning(trained_image.c.id)
        )

        with self.engine.begin() as conn:
            result = conn.execute(stmt)
            return result.scalar_one()

    def get_all_active(self):
        stmt = (
            select(trained_image)
            .where(trained_image.c.is_active == True)
        )

        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.mappings().all()
    