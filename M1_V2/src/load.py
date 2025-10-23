import pandas as pd
from pathlib import Path
from typing import Dict

class Load:
    def __init__(self, path: Path):
        self.path = path
        self.path.mkdir(parents=True, exist_ok=True)

    def to_parquet(self, dataframes: Dict[str, pd.DataFrame]):
        # Guarda cada DataFrame en formato .parquet.
        for name, df in dataframes.items():
            output_path = self.path / f"{name}.parquet"
            df.to_parquet(output_path, index=False)
            print(f"✅ Guardado: {output_path}")