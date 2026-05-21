from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel
import uuid
import asyncio
import os
from diffusers.utils import export_to_video

from app.gpu.local_gpu import LocalGPUProvider
from app.services.video_service import VideoService
from app.scheduler.job_store import create_job, update_job, get_job

router = APIRouter()
gpu_provider = LocalGPUProvider()
video_service = VideoService(gpu_provider=gpu_provider)

class GenerateRequest(BaseModel):
    prompt: str
    duration: int = 10

@router.post("/generate")
async def generate_video(data: GenerateRequest, background_tasks: BackgroundTasks):
    job_id = str(uuid.uuid4())
    
    create_job(job_id=job_id, status="processing", prompt=data.prompt)
    
    background_tasks.add_task(run_generation_task, job_id, data.prompt, data.duration)
    
    return {"job_id": job_id, "status": "processing"}

@router.get("/status/{job_id}")
async def get_status(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

def run_generation_task(job_id, prompt, duration):
    try:
        video_frames = asyncio.run(video_service.generate_monolithic_video(prompt=prompt, duration_sec=duration))
        
        output_dir = "app/static/videos"
        os.makedirs(output_dir, exist_ok=True)
        video_path = os.path.join(output_dir, f"{job_id}.mp4")
        
        export_to_video(video_frames, video_path, fps=16)
        
        video_url = f"/static/videos/{job_id}.mp4"
        update_job(job_id, status="completed", result=video_url)
        
    except Exception as e:
        update_job(job_id, status="failed", result=str(e))