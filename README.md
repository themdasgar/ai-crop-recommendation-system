# AI-Based Crop Recommendation System

**Internship alignment:** The Edunet Foundation–AICTE offer letter lists “Crop recommendation using Watson Machine Learning with AutoAI on IBM Cloud” in Week 2. This repository provides a locally runnable Python/ML baseline and a separate IBM AutoAI handoff guide.

## Features
- Seven input features: N, P, K, temperature, humidity, soil pH, rainfall.
- Random Forest classification baseline.
- Streamlit web interface.
- CSV dataset, model training script, saved baseline model.
- IBM Cloud AutoAI workflow guide and presentation/report templates.

## Run locally (Windows)
1. Install Python 3.10 or newer.
2. Extract the ZIP and open the project folder in VS Code.
3. Open Terminal and run:
   ```bash
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   python train_model.py
   streamlit run app.py
   ```
4. Open the local URL shown in the terminal (usually `http://localhost:8501`).

If `py` does not work, use `python` instead.

## Important dataset limitation
The included `data/crop_recommendation.csv` is a **synthetic educational dataset** generated for this starter project. The reported test score (94.4%) is only a software demonstration result on that synthetic dataset. It is not evidence of real-world agronomic accuracy. Replace it with a properly sourced, licensed, documented dataset and validate with local agricultural expertise before claiming practical performance.

## IBM internship workflow
Read `IBM_AUTOAI_GUIDE.md`. The offer letter mentions IBM Cloud, IBM Academic, AutoAI and project presentation. The exact access tier, current UI labels, and mentor submission requirements should be confirmed with your mentor. Do not claim this local model was deployed on IBM Cloud unless you actually complete that deployment.

## Project contents
- `app.py` — Streamlit user interface
- `train_model.py` — training/evaluation script
- `data/crop_recommendation.csv` — educational synthetic dataset
- `models/crop_model.joblib` — trained local baseline model
- `IBM_AUTOAI_GUIDE.md` — steps to reproduce the workflow in IBM Cloud AutoAI
- `PROJECT_REPORT.md` — editable project report
- `PRESENTATION_OUTLINE.md` — slide-by-slide presentation content
