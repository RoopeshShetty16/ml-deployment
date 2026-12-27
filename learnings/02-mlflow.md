# MLflow Experiment Tracking: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

MLflow records details of model-training runs so you can compare them later.
It can keep settings, measurements and references to saved files together.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A cooking notebook records ingredients, oven settings and how each cake turned out.
- **Example:** Record a model's settings and test-set MAE (average absolute prediction error) for each training run.

## 3. Prerequisites (Only What I Actually Need)

- **Training run:** One execution that trains and evaluates a model.
- **Parameter:** A setting used for the run, such as the number of trees.
- **Metric:** A measured result, such as MAE on held-out data.

## 4. Core Mechanics (How It Works Step-by-Step)

- Start an MLflow run while training or evaluating.
- Log parameters and metrics; optionally log model files as artifacts.
- Compare runs using the MLflow UI.
- Choose and save a model; deployment is a separate step.

## 5. Minimal Working Example

With MLflow installed in a Python environment, save this as `mlflow_demo.py` and run `python mlflow_demo.py`:

```python
import mlflow

with mlflow.start_run():
    mlflow.log_param("model", "example")  # Record a sample setting.
    mlflow.log_metric("mae", 12.5)  # A made-up value for this demo.
```

In the same directory, run `mlflow ui` and open `http://127.0.0.1:5000`. The demo writes local tracking files; it does not train a model or log a real evaluation.

## 6. Common Beginner Mistakes & Gotchas

- **Logging training accuracy as test performance:** Record which dataset each metric describes.
- **Comparing different test sets:** Use a consistent evaluation approach for fair comparisons.
- **UI shows no run:** Start the UI from the same directory or specify the correct tracking store.
- **Assuming tracking means deployment:** MLflow records runs; the API still needs a compatible saved model.

## 7. Going Deeper (Next Steps)

1. Log dataset versions, preprocessing settings and model artifacts.
2. Compare runs using several metrics and understand their trade-offs.
3. Explore shared tracking storage and model registry workflows.
