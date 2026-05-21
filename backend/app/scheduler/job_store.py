import uuid

# Base de données temporaire en mémoire
jobs = {}

def create_job(job_id=None, status="queued", prompt=None):
    if job_id is None:
        job_id = str(uuid.uuid4())
    
    jobs[job_id] = {
        "id": job_id,
        "status": status,
        "prompt": prompt,
        "result": None
    }
    return job_id

def update_job(job_id, status=None, result=None):
    if job_id in jobs:
        if status:
            jobs[job_id]["status"] = status
        if result:
            jobs[job_id]["result"] = result

def get_job(job_id):
    return jobs.get(job_id, None) 