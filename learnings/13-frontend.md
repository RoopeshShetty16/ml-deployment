# Optional Browser Frontend: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

A frontend is the part of an application a person sees and interacts with.
A simple browser form can collect house details, send them to the API and display the predicted price.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A restaurant menu and order form make it easy to communicate with the kitchen.
- **Example:** A user enters an area, clicks Predict and sees the API's price without writing JSON themselves.

## 3. Prerequisites (Only What I Actually Need)

- **HTML form:** A way to collect input in a web page.
- **JavaScript `fetch`:** A way for the page to send an HTTP request.
- **API schema:** The frontend must send the field names and types the model API expects.

## 4. Core Mechanics (How It Works Step-by-Step)

```text
Form input -> JavaScript POST /predict -> FastAPI -> model -> price on page
```

- The user enters values and submits the form.
- JavaScript sends those values as JSON to the API.
- The API validates the values and returns a price or an error.
- The page displays the result. Serving the page and API from the same origin (same protocol, host and port) avoids cross-origin setup for this demo.

## 5. Minimal Working Example

The project does not yet have a frontend. To try a small **temporary demo**, save this as `frontend_demo.py` in the project root:

```python
from fastapi.responses import HTMLResponse
from api.main import app  # Reuse the real API and model.


@app.get("/demo", response_class=HTMLResponse)
def demo():
    return """
    <label>Area <input id="area" type="number" value="1360"></label>
    <button onclick="predict()">Predict</button>
    <pre id="result"></pre>
    <script>
    async function predict() {
      // Other fields are fixed example values in this small demo.
      const house = {Area: Number(document.getElementById("area").value),
        Bedrooms: 5, Bathrooms: 4, Floors: 3, YearBuilt: 1970,
        Location: "Downtown", Condition: "Excellent", Garage: "No"};
      try {
        const response = await fetch("/predict", {
          method: "POST", headers: {"Content-Type": "application/json"},
          body: JSON.stringify(house)
        });
        const result = await response.json();
        document.getElementById("result").textContent = JSON.stringify(result);
      } catch (error) {
        document.getElementById("result").textContent = String(error);
      }
    }
    </script>
    """
```

From the project root in Windows PowerShell, run:

```powershell
& F:\Code\Environments\House_Prediction_Env\Scripts\python.exe -m uvicorn frontend_demo:app
```

Open `http://127.0.0.1:8000/demo`, enter an area and click Predict. The other seven fields use the sample values above; stop with Ctrl+C.

## 6. Common Beginner Mistakes & Gotchas

- **Frontend and API use different field names:** Match the API schema exactly, including capital letters.
- **Sending numbers as text:** Convert number inputs before sending JSON.
- **Cross-origin request blocked:** If the page and API use different origins, configure allowed origins deliberately; do not allow every origin by default.
- **Showing only a blank page on failure:** Display validation and network errors so the user knows what happened.

## 7. Going Deeper (Next Steps)

1. Add inputs and helpful validation messages for all house features.
2. Design a clear loading state and user-friendly error messages.
3. Add frontend tests and decide how to serve and secure the finished page.
