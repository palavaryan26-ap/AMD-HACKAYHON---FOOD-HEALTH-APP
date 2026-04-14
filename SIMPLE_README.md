# Metabolic Guard 🥗🛡️

**Predictive Nutrition Powered by AMD & Google Cloud**

Metabolic Guard is a smart food assistant built for the **AMD x Google Prom-a-thon**. Unlike standard calorie trackers, it predicts how your food will affect your energy levels based on your upcoming schedule and physical state.

## ✨ The USP
**Context-Aware Glucose Blunting:** The app doesn't just count calories; it uses your **Google Calendar** and **AMD-powered Edge Vision** to warn you about energy crashes *before* you take a bite.

## 🚀 How it Works
1.  **Scan:** Point your camera at your meal.
2.  **Analyze:** AMD Ryzen AI identifies the food locally (Privacy-First).
3.  **Context:** Google Cloud fetches your upcoming meetings and sleep data.
4.  **Nudge:** Google Gemini suggests a quick fix (e.g., "Add nuts" or "Walk for 10 mins") to keep your energy stable.

## 🛠️ Tech Stack
* **Edge AI:** AMD Ryzen AI (NPU) + YOLO
* **Cloud:** Google Cloud Platform (GCP)
* **Reasoning:** Google Gemini 2.0 Flash
* **Backend:** FastAPI (Python)
* **Database:** Google Firestore

## 📦 Quick Setup
1.  **Clone the repo:**
    ```bash
    git clone https://github.com/your-username/metabolic-guard.git
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run locally:**
    ```bash
    uvicorn main:app --reload
    ```

---
Built with ❤️ for the AMD x Google Prom-a-thon.
