from fastapi import APIRouter
from repositories.trained_image_repository import TrainedImageRepository
from schemas.trained_image import TrainedImageCreate
from db.engine import engine

router = APIRouter(prefix="/Postgres", tags=["Sample Postgres"])

repo = TrainedImageRepository(engine)

@router.post("/InsertIntoPostgres") 
async def insert_into_postgres(data: TrainedImageCreate):
    image_id = repo.insert(data.image_name)
    return {"id": image_id}
    pass

@router.get("/ListImages")
def list_images():
    return repo.get_all_active()