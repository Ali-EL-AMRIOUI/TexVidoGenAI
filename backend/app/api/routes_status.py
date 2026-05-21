from fastapi import APIRouter
from app.scheduler.job_store import get_job

router = APIRouter()

@router.get("/status/{job_id}")
def get_status(job_id: str):
    job = get_job(job_id)

    if not job:
        return {"error": "job not found"}

    return job