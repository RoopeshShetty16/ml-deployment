"""House price model preprocessing and evaluation."""

from .data_preprocessing import create_preprocessor, load_and_split_data

__all__ = ["create_preprocessor", "load_and_split_data", "evaluate_model"]


def __getattr__(name):
    if name == "evaluate_model":
        from .evaluate import evaluate_model

        return evaluate_model
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")