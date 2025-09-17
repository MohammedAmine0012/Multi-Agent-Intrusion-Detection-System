import sys

print("Python:", sys.version)

# Check key libraries
packages = [
    ("pandas", "__version__"),
    ("numpy", "__version__"),
    ("sklearn", "__version__"),
    ("joblib", "__version__"),
    ("flask", "__version__"),
    ("requests", "__version__"),
]

for name, attr in packages:
    try:
        mod = __import__(name)
        print(f"{name}:", getattr(mod, attr, "unknown"))
    except Exception as e:
        print(f"{name}: NOT INSTALLED ({e})")

# Optional checks
try:
    import scapy  # noqa: F401
    print("scapy: available")
except Exception as e:
    print(f"scapy: NOT AVAILABLE ({e})")

# Try importing orchestrator
try:
    import flask_orchestrator  # noqa: F401
    print("flask_orchestrator: import OK")
except Exception as e:
    print(f"flask_orchestrator: import FAILED ({e})")

# Try reading sample data if present
try:
    import pandas as pd
    from pathlib import Path
    p = Path("sample_data/HTTP_CICIDS2017_sample.csv")
    if p.exists():
        df = pd.read_csv(p)
        print("sample_data rows:", len(df))
        print("sample_data columns:", list(df.columns))
    else:
        print("sample_data not found (optional):", p)
except Exception as e:
    print("sample_data read failed:", e)
