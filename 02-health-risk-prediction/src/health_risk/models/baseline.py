"""A simple model to compare with the CNN."""

from sklearn.linear_model import LogisticRegression

from health_risk.data.load_data import Split


def train_logistic_regression(train: Split) -> LogisticRegression:
    """Treat every pixel as a separate number, without using its position."""
    model = LogisticRegression(class_weight="balanced", max_iter=2000)
    return model.fit(train.images.reshape(len(train.images), -1), train.labels)
