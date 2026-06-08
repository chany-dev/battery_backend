import json
import numpy as np


class NumpyEncoder(json.JSONEncoder):
    """
    JSON encoder that safely converts NumPy objects into Python native types.
    Useful for FastAPI responses containing simulation outputs.
    """

    def default(self, obj):
        # NumPy array → list
        if isinstance(obj, np.ndarray):
            return obj.tolist()

        # NumPy scalars → Python scalars
        if isinstance(obj, np.floating):
            return float(obj)

        if isinstance(obj, np.integer):
            return int(obj)

        # Fallback
        return super().default(obj)


def to_native(obj):
    """
    Recursive safe converter (more powerful than encoder alone).
    Use this inside serializers.
    """

    if isinstance(obj, np.ndarray):
        return obj.tolist()

    if isinstance(obj, np.floating):
        return float(obj)

    if isinstance(obj, np.integer):
        return int(obj)

    if isinstance(obj, dict):
        return {k: to_native(v) for k, v in obj.items()}

    if isinstance(obj, (list, tuple)):
        return [to_native(v) for v in obj]

    return obj