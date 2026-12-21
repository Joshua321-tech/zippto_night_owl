from pathlib import Path
import pandas as pd

for f in sorted(Path("data").rglob("*.csv")):
    df = pd.read_csv(f, low_memory=False)
    print(f"\n=== {f.name}: {df.shape} ===")
    print("exact duplicate rows:", df.duplicated().sum())
    print(pd.DataFrame({
        "type": df.dtypes.astype(str),
        "nulls": df.isna().sum(),
        "unique": df.nunique(),
    }))
    print(df.head(3).T)
