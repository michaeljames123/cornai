from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from inference_sdk import InferenceHTTPClient
import shutil
import os

app = FastAPI()

# Mount static directory for CSS, JS, images
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

# Initialize Inference API client
CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key=os.getenv("ROBOFLOW_API_KEY", "E7uRkyk7iBtHqTqZEw6C")
)

MODEL_ID = "corn-disease-detection-iqmao/4"

# Valid classes from your model
VALID_CLASSES = {"Blight", "Healthy"}

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ----------------- ROUTES -----------------

# Home Page (Welcome)
@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# Upload Page (form to upload images)
@app.get("/upload", response_class=HTMLResponse)
async def upload_page(request: Request):
    return templates.TemplateResponse("upload.html", {"request": request, "result": None})

# Detection logic (POST from Upload form)
@app.post("/detect", response_class=HTMLResponse)
async def detect_disease(request: Request, file: UploadFile = File(...)):
    # Save uploaded file
    file_location = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Run inference
        raw_result = CLIENT.infer(file_location, model_id=MODEL_ID)

        # Filter only Blight/Healthy predictions
        filtered = []
        for pred in raw_result.get("predictions", []):
            if pred.get("class") in VALID_CLASSES:
                filtered.append({
                    "class": pred["class"],
                    "confidence": round(pred.get("confidence", 0) * 100, 2)
                })

        result = {"predictions": filtered}

    except Exception as e:
        result = {"error": str(e)}

    # Delete uploaded file after processing
    os.remove(file_location)

    return templates.TemplateResponse("upload.html", {"request": request, "result": result})

# About Page
@app.get("/about", response_class=HTMLResponse)
async def about_page(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})

# Reset to Upload Page
@app.get("/reset")
async def reset():
    return RedirectResponse(url="/upload", status_code=303)
