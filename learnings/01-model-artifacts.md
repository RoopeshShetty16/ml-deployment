# Model Artifacts & Dependencies: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

A model artifact is the saved file that contains a trained model.
Saving preprocessing and the model together helps the API treat new inputs the same way as training inputs.
Compatible library versions let the saved file load reliably.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A recipe kit contains both the prepared ingredients and the cooking instructions, not just the finished dish.
- **Example:** Joblib saves a scikit-learn pipeline, and the API loads it to predict a price for new house features.

## 3. Prerequisites (Only What I Actually Need)

- **Training versus prediction:** Training learns from examples; prediction uses what was learned.
- **Features:** These are the input fields, such as `Area` and `Location`.
- **Python environment:** Installed library versions affect whether a saved model can load.

## 4. Core Mechanics (How It Works Step-by-Step)

- Training builds a pipeline (a sequence of preprocessing steps followed by a model).
- Joblib writes the fitted pipeline to an artifact file.
- The API loads the file once during startup.
- A request becomes a table with the expected columns; the pipeline preprocesses it and predicts a price.
- Keep the artifact, input schema and library versions together when moving to the VM.

## 5. Minimal Working Example

In Windows PowerShell, from the project root:

```powershell
# Load the existing trusted artifact with its compatible environment.
& F:\Code\Environments\House_Prediction_Env\Scripts\python.exe -c "import joblib; model = joblib.load(r'artifacts\house_price_model.joblib'); print(type(model).__name__)"
```

Expected output: `Pipeline`. The API note shows how to send this pipeline real inputs.

## 6. Common Beginner Mistakes & Gotchas

- **Different scikit-learn versions:** This saved model uses 1.8.0; use the matching version instead of assuming newer is safe.
- **Missing preprocessing:** Save and load the full fitted pipeline, not only the final estimator.
- **Wrong columns:** Keep input names and types aligned with those used for training.
- **Untrusted model file:** Never load a Joblib file from an untrusted source; loading it can execute code.

## 7. Going Deeper (Next Steps)

1. Record model version, training data version and evaluation results together.
2. Lock and test all important dependency versions in the deployment environment.
3. Monitor changes in input data and model performance after deployment.
