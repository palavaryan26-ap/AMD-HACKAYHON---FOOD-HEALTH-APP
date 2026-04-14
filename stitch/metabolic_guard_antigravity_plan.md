# Execution Plan: The Metabolic Guard
**AMD x Google Prom-a-thon Submission**
**Team/Recipient:** Antigravity

## Executive Summary
**The Metabolic Guard** shifts the paradigm from reactive calorie counting to **Predictive Glucose Blunting**. By combining local edge-AI vision (AMD) with cloud-based contextual reasoning (Google Cloud & Gemini), the application intercepts dietary choices *before* consumption, analyzing physiological context and scheduling demands to prevent metabolic crashes.

---

## Phase 1: The Edge (The Vision Engine)
**Objective:** Zero-latency, privacy-first food recognition running completely locally.
**Tech Stack:** AMD Ryzen AI NPU, Python, OpenCV, YOLO/MobileNet.

* **Actionable Steps:**
    1.  **Model Selection:** Deploy a quantized object detection model (e.g., YOLOv8-nano) optimized for AMD ROCm.
    2.  **Computer Vision Pipeline:** Set up a live camera feed capture. Apply real-time bounding boxes around food items on the plate.
    3.  **Macro Estimation Mapping:** Map identified classes (e.g., "White Rice") to a static JSON dictionary of macronutrient profiles (high carb, low protein).
    4.  **Output:** A localized JSON payload generated instantly: `{"detected": "Pasta", "glycemic_load": "High"}`.
* **Execution Note:** Treat this pipeline similarly to tracking spatial coordinates in real-time. Fast frame-processing and accurate localized bounding boxes are the priority here over massive cloud datasets.

---

## Phase 2: The Cloud (The Reasoning Engine)
**Objective:** Synthesize local visual data with dynamic user context to generate actionable health nudges.
**Tech Stack:** Google Cloud Platform (Cloud Run), FastAPI (Python), Vertex AI (Gemini 2.0 Flash).

* **Actionable Steps:**
    1.  **Backend Scaffolding:** Build a lightweight FastAPI application with a core `/api/v1/analyze` endpoint.
    2.  **Context Aggregation:** Within the endpoint, accept the Phase 1 JSON. Mock or fetch upcoming user schedule data (e.g., "1-hour high-stakes meeting at 2 PM") and physiological baselines (e.g., "Poor sleep").
    3.  **Vertex AI Integration:** Construct a rigorous system prompt for Gemini: *"Analyze this food profile against the user's upcoming schedule and stress levels. Predict the metabolic response. Output a 1-sentence behavioral tweak to flatten the glucose spike."*
    4.  **Deployment:** Containerize the FastAPI app using Docker and deploy to Google Cloud Run for serverless, scalable hosting.

---

## Phase 3: The Interface (The Web Dashboard)
**Objective:** A seamless, responsive front-end for users to interact with the camera and receive nudges.
**Tech Stack:** React.js or HTML/TailwindCSS (Mobile-first web approach).

* **Actionable Steps:**
    1.  **Architecture:** Bypass native app compilation times for the hackathon. Build a highly responsive, mobile-optimized web application.
    2.  **UI/UX Flow:**
        * Clean, minimalist landing page.
        * "Scan Meal" button that accesses the device camera via WebRTC/HTML5 API.
        * Overlay UI that displays the Phase 1 bounding boxes.
    3.  **Nudge Delivery:** A notification card that pops up with Gemini's response (e.g., *"Warning: High Carb Load before 2 PM Meeting. Add 10g of protein to stabilize energy."*).
* **Execution Note:** Focus on clean layouts, professional branding, and intuitive navigation—traits essential for a polished, production-ready e-commerce or SaaS interface.

---

## Phase 4: The Pitch & Presentation
**Objective:** Communicate the business value and technical synergy to the judges.
**Focus:** Strategic corporate communication and technical ROI.

* **Actionable Steps:**
    1.  **The Hook:** Start with the problem: "Tracking calories after you eat is like checking the weather after you're wet."
    2.  **The Tech Synergy (The 'Why'):**
        * *Why AMD?* Privacy and speed. We process the camera feed locally on the NPU so images of user's homes/food never go to the cloud.
        * *Why Google?* Contextual intelligence. Gemini reasons across multi-modal data streams (Calendar + Food).
    3.  **Slide Design:** Minimal text, high-contrast visuals, and architecture flowcharts. Use professional, persuasive formatting to make a strong corporate impression.
    4.  **The Demo:** Have a pre-recorded video of the end-to-end flow as a backup, but aim for a live web-dashboard demonstration.

---

## Immediate Next Steps for Antigravity:
1.  **Dev 1:** Secure the YOLO model and run it through OpenCV to draw bounding boxes on a local webcam feed (Phase 1).
2.  **Dev 2:** Write the FastAPI wrapper, integrate the Vertex AI SDK, and deploy it to GCP Cloud Run (Phase 2).
3.  **Dev 3 / PM:** Build the frontend web UI and draft the Gemini system prompt to test in Google AI Studio (Phase 3 & 4).
