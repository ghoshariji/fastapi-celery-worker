from fastapi import FastAPI
from concurrent.futures import ThreadPoolExecutor
import time

app = FastAPI()
executor = ThreadPoolExecutor(max_workers=10)

def heavy_loop():
    total = 0
    for i in range(200_000_000):
        total += i
    return total

@app.get("/thread-heavy")
def thread_heavy():
    future = executor.submit(heavy_loop)
    return {"result": future.result()}


# FastAPI + ThreadPoolExecutor (STILL BLOCKS due to GIL)