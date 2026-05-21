from queue import Queue
from threading import Thread
from time import sleep

class JobQueue:
    def __init__(self):
        self.queue = Queue()

    def add_job(self, job_func, *args, **kwargs):
        self.queue.put((job_func, args, kwargs))

    def worker(self):
        while True:
            job_func, args, kwargs = self.queue.get()
            print(f"[Scheduler] Starting job {job_func.__name__} with args={args}, kwargs={kwargs}")
            job_func(*args, **kwargs)
            print(f"[Scheduler] Finished job {job_func.__name__}")
            self.queue.task_done()

    def start(self, num_workers=1):
        for _ in range(num_workers):
            t = Thread(target=self.worker, daemon=True)
            t.start()