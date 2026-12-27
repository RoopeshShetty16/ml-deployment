# FastAPI & Pydantic: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

FastAPI lets a Python program receive requests and return answers over a network.
Here, it gives the trained model a way to receive house details and return a price.
Pydantic checks that the incoming details have the expected shape.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A restaurant waiter takes an order, checks it, brings it to the kitchen and returns the result.
- **Example:** A browser sends house details to `/predict`; FastAPI checks the input, calls the model and returns a price as JSON (text with named values).

## 3. Prerequisites (Only What I Actually Need)

- **Python functions:** Each API route is handled by a function.
- **HTTP requests:** A client asks a server for something; `GET` usually reads, while `POST` sends data.
- **JSON:** Requests and responses use named fields such as `"Area": 1360`.

## 4. Core Mechanics (How It Works Step-by-Step)

```text
Browser -> POST /predict -> Pydantic validation -> loaded model -> JSON price
```

- Uvicorn runs the FastAPI application as a web server.
- At startup, the current project loads its saved model once.
- `GET /health` checks that the service responds; it does not test a prediction.
- `POST /predict` validates house details and calls the model.
- `/docs` shows interactive documentation; **Schemas** describes the request and response fields.

## 5. Minimal Working Example

From the project root in Windows PowerShell, start the **existing** API:

```powershell
# Use the environment that matches the saved model.
& F:\Code\Environments\House_Prediction_Env\Scripts\python.exe -m uvicorn api.main:app
```

Open `http://127.0.0.1:8000/docs`, expand **POST /predict**, select **Try it out**, and submit:

```json
{
  "Area": 1360,
  "Bedrooms": 5,
  "Bathrooms": 4,
  "Floors": 3,
  "YearBuilt": 1970,
  "Location": "Downtown",
  "Condition": "Excellent",
  "Garage": "No"
}
```

Expect JSON with a `predicted_price` field. Stop the server with Ctrl+C.

## 6. Common Beginner Mistakes & Gotchas

- **Server is not running:** Start Uvicorn from the project root before opening `/docs`.
- **Missing or misspelled field:** Use the field names shown in the schema; capitalization matters.
- **HTTP 422:** An input failed validation, for example a negative `Area`; read the response details.
- **Model fails to load:** Use the scikit-learn version used to save it; the current artifact requires 1.8.0.

## 7. Going Deeper (Next Steps)

1. Learn startup and shutdown handling for shared resources.
2. Add clearer error handling and separate readiness checks from basic health checks.
3. Add authentication and request limits before exposing the API publicly.