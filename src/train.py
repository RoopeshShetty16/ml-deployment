import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline

if __package__:
    from .data_preprocessing import MODEL_PATH, create_preprocessor, load_and_split_data
    from .evaluate import evaluate_model
else:
    from data_preprocessing import MODEL_PATH, create_preprocessor, load_and_split_data
    from evaluate import evaluate_model


def main():
    X_train, X_test, y_train, y_test = load_and_split_data()
    model = Pipeline(
        [
            ("preprocess", create_preprocessor()),
            (
                "regressor",
                RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1),
            ),
        ]
    )
    model.fit(X_train, y_train)
    evaluate_model(model, X_train, X_test, y_train, y_test)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)
    print(f"Saved model: {MODEL_PATH}")


if __name__ == "__main__":
    main()
