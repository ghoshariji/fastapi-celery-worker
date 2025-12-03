from fastapi import FastAPI
from multiprocessing import Process, Pipe

app = FastAPI()

def heavy_loop():
    total = 0
    for i in range(200_000_000):
        total += i
    return total

def run_in_process(conn):
    result = heavy_loop()
    conn.send(result)
    conn.close()

@app.get("/mp-heavy")
def mp_heavy():
    parent_conn, child_conn = Pipe()
    process = Process(target=run_in_process, args=(child_conn,))
    process.start()
    process.join()  # ❌ blocks API until complete
    result = parent_conn.recv()
    return {"result": result}

# FastAPI + MULTIPROCESSING (works but messy)