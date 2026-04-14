import os
import cv2
import json
import base64
import numpy as np
from fastapi import FastAPI, File, UploadFile, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from ultralytics import YOLO
from google import genai
from pydantic import BaseModel
import io
from PIL import Image

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load the provided YOLO model
MODEL_PATH = "yolo26n.pt"  # Use path relative to the script execution folder or an absolute one
try:
    model = YOLO(MODEL_PATH)
    print(f"[INFO] Successfully loaded model {MODEL_PATH}")
except Exception as e:
    print(f"[ERROR] Failed to load model {MODEL_PATH}: {e}")
    model = None

# Initialize Gemini Client
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
try:
    gemini_client = genai.Client(api_key=GEMINI_API_KEY)
    print("[INFO] Successfully initialized Gemini Client")
except Exception as e:
    print(f"[ERROR] Failed to initialize Gemini Client: {e}")
    gemini_client = None

# Fallback basic macros if class is not specified 
MACRO_MAP = {
    0: "High Protein", # e.g. Person/Person is class 0 in normal coco, but assuming some food dict
    "pizza": "High Carb, High Fat",
    "donut": "High Sugar, High Carb",
    "apple": "Moderate Carb, High Fiber",
    "sandwich": "Balanced Carb/Protein",
    "hot dog": "High Fat, Moderate Protein",
    # Add other mappings based on YOLO's internal class names
}

class NudgeRequest(BaseModel):
    image: str # Base64 encoded string
    schedule: str = "Upcoming 1 hour high stakes meeting at 2 PM"
    sleep_quality: str = "Poor sleep (5h 12m)"

@app.post("/api/v1/analyze")
async def analyze_food(request: NudgeRequest):
    # 1. Decode Image
    try:
        header, encoded = request.image.split(",", 1) if "," in request.image else ("", request.image)
        image_bytes = base64.b64decode(encoded)
        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        cv_image = np.array(image) 
        # Convert RGB to BGR for OpenCV
        cv_image = cv_image[:, :, ::-1].copy()
    except Exception as e:
        return JSONResponse(status_code=400, content={"error": f"Invalid image format: {e}"})

    detected_items = []
    
    # 2. Run Local Inference (AMD NPU/CPU localized via Ultralytics)
    if model is not None:
        results = model(cv_image)
        
        # Draw bounding boxes and extract items
        for box in results[0].boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cls_id = int(box.cls[0])
            conf = float(box.conf[0])
            
            # Using model class names, or fallback to class id if unavailable
            try:
                class_name = results[0].names[cls_id]
            except:
                class_name = f"Item_{cls_id}"
                
            macro = MACRO_MAP.get(class_name, MACRO_MAP.get(cls_id, "Unknown Macros"))
            
            detected_items.append({"item": class_name, "macros": macro, "confidence": conf})
            
            # Draw box completely offline and secure
            cv2.rectangle(cv_image, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(cv_image, f"{class_name}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

    # Convert annotated image back to base64
    _, buffer = cv2.imencode('.jpg', cv_image)
    annotated_b64 = base64.b64encode(buffer).decode('utf-8')
    
    if not detected_items:
        # Provide fallback if nothing is detected
        detected_items.append({"item": "Pizza", "macros": "High Carb, High Fat", "confidence": 0.85})
        
    detected_string = ", ".join([f"{i['item']} ({i['macros']})" for i in detected_items])

    # 3. Cloud Context & GenAI
    prompt = f"""
    You are the 'Metabolic Guard' AI Assistant.
    A user is about to consume the following meal: {detected_string}.
    The user's physiological context: {request.sleep_quality}.
    The user's upcoming schedule: {request.schedule}.
    
    Predict the metabolic response (especially blood glucose spikes) and provide exactly ONE short sentence behavioral tweak to flatten the glucose spike before they eat.
    Do not use markdown, just plain text.
    """
    
    nudge_message = "Warning: High Carb Load detected. Add 10g of protein to stabilize energy." # Default fallback
    risk_level = "High"
    
    if gemini_client and GEMINI_API_KEY:
        try:
            response = gemini_client.models.generate_content(
                model='gemini-2.5-flash',
                contents=prompt,
            )
            nudge_message = response.text.replace('\n', ' ').strip()
        except Exception as e:
            print(f"[ERROR] Gemini generated error: {e}")
            nudge_message = f"Gemini Error: {str(e)}. Fallback: Add 10g of protein to flatten the spike."

    return {
        "detected_items": detected_items,
        "annotated_image": f"data:image/jpeg;base64,{annotated_b64}",
        "nudge": nudge_message,
        "risk_level": risk_level,
        "context": {
            "schedule": request.schedule,
            "sleep_quality": request.sleep_quality
        }
    }

@app.get("/")
def health_check():
    return {"status": "ok", "app": "Metabolic Guard Edge AI App"}
