from fastapi import FastAPI
from router.postgres_sample import router as postgres_sample_router
from db.engine import engine
from db.metadata import metadata

app = FastAPI()

app.include_router(postgres_sample_router)

@app.on_event("startup")
def on_startup():
    metadata.create_all(bind=engine)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)