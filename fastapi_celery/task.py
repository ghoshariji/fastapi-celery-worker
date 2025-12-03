from .celery_app import celery_app

@celery_app.task
def heavy_loop_task():
    total = 0
    for i in range(200_000_000):
        total += i
    return total
