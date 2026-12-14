# IBM Cloud AutoAI Guide (internship-aligned)

The offer letter's Week 2 schedule specifically names a crop recommendation project using Watson Machine Learning with AutoAI on IBM Cloud. This guide explains the intended handoff; cloud screens and available services can change, so follow the mentor's current instructions.

## Before starting
- Sign in to IBM Cloud and complete the IBM Academic / IBM Cloud registration requested by the internship.
- Confirm with the mentor which IBM Cloud region, service plan and project workspace to use.
- Check the current availability and any usage limits of watsonx / Watson Machine Learning AutoAI in your account. Do not assume every account has the same free tier.

## Prepare the dataset
1. Use a CSV with one row per crop observation.
2. Keep input columns: `N`, `P`, `K`, `temperature`, `humidity`, `ph`, `rainfall`.
3. Set `label` as the target column (crop name).
4. Use a documented, legally usable and preferably field-sourced dataset for any real-world claim. The included CSV in this starter kit is synthetic and for demonstration only.
5. Review missing values, duplicates, units, class balance and outliers.

## AutoAI workflow (high-level)
1. Open the IBM Cloud project / watsonx machine learning environment provided by your mentor.
2. Create or open a project and add the prepared CSV as a data asset.
3. Launch the AutoAI experiment.
4. Select `label` as the prediction/target column and choose a classification experiment.
5. Review the generated pipelines and validation metrics. Use a holdout split or cross-validation as advised by the mentor.
6. Compare candidate pipelines using appropriate metrics (accuracy, precision, recall, F1 and confusion matrix); do not choose only by a single score.
7. Save the selected pipeline/model and deploy it only if the project account and mentor instructions allow it.
8. Test with records not used during training. Record model version, dataset source, experiment settings and limitations.
9. Capture screenshots of the actual IBM Cloud experiment and deployment for your presentation. Never use mock screenshots as proof.

## How this local starter project relates
- Local `train_model.py` demonstrates the same supervised classification problem using Scikit-learn Random Forest.
- `app.py` demonstrates how end users enter soil/weather features and receive a predicted crop.
- For the internship deliverable, discuss with your mentor whether to submit the IBM AutoAI pipeline, the local app, or both.
- Do not state that the local `.joblib` model is an IBM AutoAI model. They are separate implementations of the same problem.

## Suggested mentor questions
1. Is the final submission required to use IBM AutoAI, or is a Python/Scikit-learn implementation accepted as supporting work?
2. Which dataset/source should we use for the final experiment?
3. Is deployment required, or are experiment results and a PPT sufficient?
4. Which screenshots and evaluation metrics are required?
