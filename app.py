from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import stega_engine as se
import cv2
import numpy as np
import base64
import os

app = FastAPI()

@app.post("/advisor")
async def get_advice(file: UploadFile = File(...)):
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    split, justification = se.consult_advisor(img)
    return {"split": split, "justification": justification}

@app.post("/reconstruct")
async def reconstruct_map(file: UploadFile = File(...), region: str = Form("South America")):
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    enhanced_img, message = se.ai_super_resolve(img, region)
    
    # Encode back to base64
    _, buffer = cv2.imencode('.png', enhanced_img)
    b64_str = base64.b64encode(buffer).decode('utf-8')
    
    return {"image": f"data:image/png;base64,{b64_str}", "message": message}

@app.get("/")
async def read_index():
    return FileResponse('index.html')

# Static files mount MUST be at the end to avoid intercepting API routes
app.mount("/", StaticFiles(directory=".", html=True), name="static")

if __name__ == "__main__":
    print("Starting Uvicorn server on port 8002...")
    uvicorn.run(app, host="0.0.0.0", port=8002)
