import joblib
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, r2_score

if __package__:
    from .data_preprocessing import MODEL_PATH, load_and_split_data
else:
    from data_preprocessing import MODEL_PATH, load_and_split_data


def evaluate_model(model, X_train, X_test, y_train, y_test):
    predictions = model.predict(X_test)
    baseline = DummyRegressor(strategy="median")
    baseline.fit(X_train, y_train)

    scores = {
        "model_mae": mean_absolute_error(y_test, predictions),
        "baseline_mae": mean_absolute_error(y_test, baseline.predict(X_test)),
        "model_r2": r2_score(y_test, predictions),
    }
    print(f"Model MAE: {scores['model_mae']:,.2f}")
    print(f"Baseline MAE: {scores['baseline_mae']:,.2f}")
    print(f"Model R²: {scores['model_r2']:.3f}")
    return scores


def main():
    X_train, X_test, y_train, y_test = load_and_split_data()
    model = joblib.load(MODEL_PATH)
    evaluate_model(model, X_train, X_test, y_train, y_test)


if __name__ == "__main__":
    main()
