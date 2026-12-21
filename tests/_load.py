"""Load a student's file from the folder in LAB_SUBMISSION_DIR."""
import importlib.util
import os
from pathlib import Path


def load(name):
    folder = os.environ.get("LAB_SUBMISSION_DIR")
    if not folder:
        raise RuntimeError("Run the tests through: python3 tools/check.py <your-username>")
    path = Path(folder) / f"{name}.py"
    if not path.exists():
        raise FileNotFoundError(f"{path} doesn't exist. Copy starter/{name}.py "
                                f"into your folder first.")
    spec = importlib.util.spec_from_file_location(f"student_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
