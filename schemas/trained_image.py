from pydantic import BaseModel

class TrainedImageCreate(BaseModel):
    image_name: str


class TrainedImageRead(BaseModel):
    id: int
    image_name: str
    is_active: bool