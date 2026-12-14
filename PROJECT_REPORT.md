# Project Report: AI-Based Crop Recommendation System

## 1. Abstract
This project demonstrates a supervised machine-learning classification system that recommends a crop label from soil nutrient and weather inputs. It is designed as a learning project aligned with the crop recommendation activity named in the Edunet Foundation–AICTE AI & Cloud internship offer letter.

## 2. Problem statement
Selecting a crop depends on several soil and climate conditions. This prototype demonstrates how structured input features can be used by a classifier to produce a crop suggestion.

## 3. Objectives
- Prepare and inspect a tabular dataset.
- Train a supervised classification model.
- Evaluate it on a held-out test split.
- Build a simple interface for entering values and viewing a prediction.
- Understand how the same task can be explored with IBM Cloud AutoAI.

## 4. Tools and technologies
Python, Pandas, NumPy, Scikit-learn, Random Forest, Joblib, Streamlit, Jupyter Notebook (optional), IBM Cloud AutoAI (separate internship workflow).

## 5. Input features
N, P and K represent nutrient values in the dataset; temperature is in °C; humidity is in percent; pH is soil pH; rainfall is in mm. Confirm units and measurement methods for any real dataset.

## 6. Methodology
1. Load the CSV using Pandas.
2. Separate seven input features and the crop label.
3. Split into training and test sets using stratification.
4. Train a Random Forest classifier.
5. Evaluate predictions on the held-out test set.
6. Save the model with Joblib.
7. Load the model in a Streamlit application and accept user inputs.

## 7. Evaluation
The starter dataset is synthetic and generated from illustrative crop-specific ranges. The baseline hold-out accuracy is **94.4%** on this synthetic dataset. This score is not a real-world performance claim and must not be presented as one.

## 8. Result
The prototype accepts soil/weather inputs and displays a predicted crop label with the model's top three class scores. These scores are model scores, not calibrated probabilities of successful harvest.

## 9. Limitations
- The included dataset is synthetic and not field-validated.
- Real crop suitability also depends on region, season, irrigation, soil type, pests, market conditions and local agronomic guidance.
- Model predictions may be wrong outside the training data distribution.
- The app is an educational prototype, not a substitute for agricultural experts.

## 10. Future scope
- Replace synthetic data with a documented, licensed and regionally relevant dataset.
- Include location, season, soil type, irrigation and local crop calendars.
- Validate with agricultural scientists / extension officers and field outcomes.
- Compare multiple algorithms and assess class-wise precision, recall and F1.
- Run an IBM Cloud AutoAI experiment and document its actual results.
- Deploy a monitored API only after validation.

## 11. Conclusion
The project demonstrates an end-to-end supervised ML workflow and a simple user-facing app. It aligns with the crop recommendation topic in the internship schedule while clearly separating the local Scikit-learn prototype from the IBM Cloud AutoAI workflow.
