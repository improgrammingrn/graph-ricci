import pandas as pd


def read_csv(path, weighted=False):
    """
    reads a CSV file containing graph edges; checks conditions.

    file must have source and target columns.
    if graph is weighted, it must also have a weight column.
    """

    data = pd.read_csv(path)

    if "source" not in data.columns or "target" not in data.columns:
        raise ValueError("CSV file must contain 'source' and 'target' columns.")

    if weighted:
        if "weight" not in data.columns:
            raise ValueError("A weighted graph must have a 'weight' column.")

        if data["weight"].isna().any():
            raise ValueError("Edge weights cannot be empty.")

        if (data["weight"] <= 0).any():
            raise ValueError("Edge weights must be greater than zero.")

    return data
