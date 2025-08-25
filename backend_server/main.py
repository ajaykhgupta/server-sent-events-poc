from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import asyncio
from logger import generate_log_line

app = FastAPI()

# Mount static folder if needed
app.mount("/home/ajay/projects/files/interesting_mini_proj/server_sent_events/ui", StaticFiles(directory="/home/ajay/projects/files/interesting_mini_proj/server_sent_events/ui"), name="ui")

async def log_stream():
    while True:
        log_line = await generate_log_line()
        yield f"data: {log_line} \n\n"
        await asyncio.sleep(1)


@app.get("/logs")
async def logger():
    return StreamingResponse(log_stream(), media_type="text/event-stream")


@app.get("/")
async def root():
    return FileResponse("/home/ajay/projects/files/interesting_mini_proj/server_sent_events/ui/index.html")