import math
from .io import read_csv


def create_graph(path, directed=False, weighted=False):
    """
    create graph from a CSV edge list.

    wupports directed and undirected graphs,
    with or without edge weights.
    """

    data = read_csv(path, weighted)

    graph = {
        "directed": directed,
        "weighted": weighted,
        "adjacency": {}
    }

    for _, row in data.iterrows():
        source = row["source"]
        target = row["target"]

        if weighted:
            weight = float(row["weight"])
        else:
            weight = 1.0

  
