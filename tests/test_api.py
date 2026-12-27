import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from api.main import app


HOUSE = {
    "Area": 1360,
    "Bedrooms": 5,
    "Bathrooms": 4,
    "Floors": 3,
    "YearBuilt": 1970,
    "Location": "Downtown",
    "Condition": "Excellent",
    "Garage": "No",
}


class FakeModel:
    def predict(self, features):
        assert features.to_dict(orient="records") == [HOUSE]
        return [123456.0]


class ApiTests(unittest.TestCase):
    def test_prediction_and_validation(self):
        with patch("api.main.MODEL_PATH") as path, patch(
            "api.main.joblib.load", return_value=FakeModel()
        ) as load:
            path.is_file.return_value = True
            with TestClient(app) as client:
                self.assertEqual(client.get("/health").json(), {"status": "ok"})
                response = client.post("/predict", json=HOUSE)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json(), {"predicted_price": 123456.0})

                invalid = {**HOUSE, "Area": -1}
                self.assertEqual(client.post("/predict", json=invalid).status_code, 422)
                self.assertEqual(
                    client.post("/predict", json={**HOUSE, "Area": "Infinity"}).status_code,
                    422,
                )
                missing = {key: value for key, value in HOUSE.items() if key != "Location"}
                self.assertEqual(client.post("/predict", json=missing).status_code, 422)
                self.assertEqual(
                    client.post("/predict", json={**HOUSE, "unexpected": 1}).status_code,
                    422,
                )
            load.assert_called_once_with(path)

    def test_missing_model_stops_startup(self):
        with patch("api.main.MODEL_PATH") as path:
            path.is_file.return_value = False
            with self.assertRaisesRegex(RuntimeError, "Model not found"):
                with TestClient(app):
                    pass


if __name__ == "__main__":
    unittest.main()
