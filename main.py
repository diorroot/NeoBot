from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
import uvicorn

app = FastAPI()
last_signal = ""

@app.post("/signal")
async def receive_signal(request: Request):
    global last_signal
    body = await request.body()
    last_signal = body.decode("utf-8").strip()
    print("📥 Signal received:\n", last_signal)
    process_signal(last_signal)
    return {"status": "ok"}

@app.get("/signal")
def get_signal():
    return PlainTextResponse(last_signal)

@app.get("/")
def root():
    return {"message": "🟢 Server is working"}

@app.get("/test")
def test_signal():
    test = "ORDER_TYPE=BUY\nSYMBOL=XAUUSDm\nLOT=0.1\nSL=0\nTP=0\nCOMMENT=Test"
    print("🧪 Sending test signal:\n", test)
    process_signal(test)
    return {"status": "Test signal sent"}

def process_signal(raw: str):
    lines = [x.strip() for x in raw.splitlines() if "=" in x]

    try:
        params = dict(line.split("=", 1) for line in lines)
    except ValueError:
        print("❌ Invalid signal format")
        return

    print("📊 Parsed Params:")
    for k, v in params.items():
        print(f"{k.upper():<8}: {v}")

# 🔥 Гарантированно запускается, когда ты нажимаешь Run на Replit
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)