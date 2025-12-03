from fastapi import FastAPI
from .tasks import heavy_loop_task

app = FastAPI()

@app.get("/celery-heavy")
def celery_heavy():
    task = heavy_loop_task.delay()   # ⬅️ async background
    return {"task_id": task.id}

@app.get("/task-status/{task_id}")
def task_status(task_id: str):
    from celery.result import AsyncResult
    res = AsyncResult(task_id)
    return {"task_id": task_id, "state": res.state, "result": res.result}
