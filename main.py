from fastapi import FastAPI

app = FastAPI()

def heavy_loop():
    # Heavy CPU work
    total = 0
    for i in range(200_000_000):
        total += i
    return total

@app.get("/heavy")
def heavy():
    result = heavy_loop()  # ❌ Blocks server
    return {"result": result}
