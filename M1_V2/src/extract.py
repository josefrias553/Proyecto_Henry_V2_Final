import pandas as pd

class Extract:
    def __init__(self, path):
        self.path = path

    def from_csv(self) -> pd.DataFrame:
        df = pd.read_csv(self.path)
        return df

    def from_directory(self) -> pd.DataFrame:
        dataframes = {}
        for csv_file in self.path.glob("*.csv"):
            dataframes[csv_file.stem] = pd.read_csv(csv_file)
        return dataframes