# API Testing & Pytest: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

Automated tests repeat checks so you can catch problems after changes.
Pytest is a tool that finds and runs Python tests, including tests for an API.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A pre-flight checklist repeats important safety checks before each flight.
- **Example:** A test sends valid and invalid house details and checks the API's responses.

## 3. Prerequisites (Only What I Actually Need)

- **Python functions and assertions:** Tests compare actual results with expected results.
- **HTTP response codes:** `200` means success; `422` means the input failed validation.
- **FastAPI routes:** You need to know what `/health` and `/predict` are supposed to do.

## 4. Core Mechanics (How It Works Step-by-Step)

- Create a test with an example input and an expected result.
- Run the test using a test runner.
- The runner reports passes and failures; read a failure before changing code.
- Re-run the relevant tests after changes and in CI.

## 5. Minimal Working Example

From the project root in Windows PowerShell, run the **existing** tests without installing extra tools:

```powershell
# unittest is included with Python; these tests use a fake model.
& F:\Code\Environments\House_Prediction_Env\Scripts\python.exe -m unittest discover -s tests -v
```

The tests exercise API validation and startup behavior. Because they use a fake model, also run a separate real-model prediction to verify the artifact.

## 6. Common Beginner Mistakes & Gotchas

- **Assuming a fake model proves the real artifact works:** Test a real prediction separately.
- **Testing only valid input:** Include missing fields and invalid values.
- **Wrong working directory or interpreter:** Run from the project root with the intended environment.
- **Assuming Pytest is installed:** The current requirements do not list it; `unittest` can run the existing tests.

## 7. Going Deeper (Next Steps)

1. Add integration tests that load the actual model in a controlled environment.
2. Use reusable test data and isolate tests from network or shared state.
3. Run focused tests automatically on every pull request.
