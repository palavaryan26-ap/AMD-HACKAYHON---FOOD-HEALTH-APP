# End-to-End Workflow: The Metabolic Guard
**Team:** Antigravity
**Event:** AMD x Google Prom-a-thon

## The Complete Data Pipeline

### Step 1: User Interface Trigger (T = 0.0s)
* **User Action:** Opens the app and taps "Scan Meal".
* **Tech:** React.js / HTML5 WebRTC.
* **Result:** Captures a high-resolution frame of the food.

### Step 2: AMD Edge Processing (T = +0.2s)
* **Tech:** AMD Ryzen AI NPU + YOLOv8/MobileNet (Local).
* **Process:** The image is analyzed completely offline on the device for zero latency and total privacy. Bounding boxes are drawn.
* **Output Payload:** `{"detected_item": "Pasta", "macros": "High Carb"}`

### Step 3: GCP Context Aggregation (T = +0.5s)
* **Tech:** Python FastAPI + Google Cloud Run.
* **Process:** The frontend sends the Step 2 payload to the cloud. The backend simultaneously fetches user context (Calendar events, mock Health data).
* **Output Payload:** `{"meal": "High Carb", "context": {"schedule": "Interview in 45 mins", "sleep": "Poor"}}`

### Step 4: Gemini Reasoning Engine (T = +1.2s)
* **Tech:** Google Gemini 2.0 Flash via Vertex AI.
* **Process:** The backend sends the combined payload to Gemini with strict system instructions to predict metabolic response.
* **Output Payload:** `{"risk": "High", "nudge": "Add protein now to prevent a crash during your interview."}`

### Step 5: The UI Nudge (T = +2.0s)
* **Tech:** React.js / Frontend.
* **Process:** The frontend receives the Gemini payload and instantly renders a clean, actionable warning card over the camera feed.

### Step 6: The Metabolic Ledger (Asynchronous)
* **Tech:** Google Firestore.
* **Process:** User accepts the nudge, and the data is logged to refine future predictions.

---
**Hackathon Priority:** Start by getting Step 1 and Step 2 connected so you have a working camera drawing bounding boxes locally on AMD hardware.
