import pandas as pd
from typing import Dict, List

class Transform:
    def __init__(self, dataframes: Dict[str, pd.DataFrame]):
        # copia superficial para no mutar el dict original externo
        self.dataframes = {k: v.copy() for k, v in dataframes.items()}
        # Estandarizar columnas en todos los dataframes inmediatamente
        for name, df in self.dataframes.items():
            self.dataframes[name] = self._estandarizar_columnas(df)

    # LIMPIEZA GENERAL 🍎
    def _estandarizar_columnas(self, df: pd.DataFrame) -> pd.DataFrame:
        # Convierte nombres de columnas a minúsculas y reemplaza espacios por guiones bajos.
        df = df.copy()
        df.columns = (
            df.columns
            .astype(str)
            .str.strip()
            .str.lower()
            .str.replace(r"\s+", "_", regex=True)
        )
        return df

    def _eliminar_duplicados(self, df: pd.DataFrame) -> pd.DataFrame:
        # Elimina filas duplicadas.
        return df.drop_duplicates()

    def _espacios_string(self, df: pd.DataFrame) -> pd.DataFrame:
        # Elimina espacios extra en columnas tipo string de forma segura ante NaN.
        df = df.copy()
        # Convertir object -> string dtype para aplicar .str.* de forma segura
        str_cols = df.select_dtypes(include=["object", "string"]).columns
        for col in str_cols:
            # mantener NaN como <NA> de pandas string dtype
            df[col] = df[col].astype("string").str.strip()
        return df

    # CONVERSIONES DE TIPOS 🍎
    def convertir_fechas(self, columnas_por_df: Dict[str, List[str]]):
        # Convierte columnas específicas a tipo datetime.
        for name, cols in columnas_por_df.items():
            df = self.dataframes.get(name)
            if df is None:
                continue
            for col in cols:
                col_std = col.strip().lower().replace(" ", "_")
                if col_std in df.columns:
                    df[col_std] = pd.to_datetime(df[col_std], errors="coerce")
            self.dataframes[name] = df
        return self

    def convertir_numericos(self, columnas_por_df: Dict[str, List[str]]):
        # Convierte columnas específicas a tipo numérico.
        for name, cols in columnas_por_df.items():
            df = self.dataframes.get(name)
            if df is None:
                continue
            for col in cols:
                col_std = col.strip().lower().replace(" ", "_")
                if col_std in df.columns:
                    df[col_std] = pd.to_numeric(df[col_std], errors="coerce")
            self.dataframes[name] = df
        return self

    # LIMPIEZA ESPECÍFICA POR TABLA 🍎
    def limpiar_sales(self):
        # Limpieza específica para la tabla 'sales'.
        df = self.dataframes.get("sales")
        if df is None:
            return self

        df = df.copy()

        # Asegurar que columnas claves existan (estandarizadas)
        required_fk = ["salespersonid", "customerid", "productid"]
        present_fk = [c for c in required_fk if c in df.columns]
        if present_fk:
            df = df.dropna(subset=present_fk)

        # Si existe totalprice dropearla ya que no es necesaria
        if "totalprice" in df.columns:
            df = df.drop(columns=["totalprice"])

        self.dataframes["sales"] = df
        return self

    def limpiar_products(self):
        # Limpieza específica para la tabla 'products'.
        df = self.dataframes.get("products")
        if df is None:
            return self

        df = df.copy()

        # Asegurar que price exista y filtrar precios válidos
        if "price" in df.columns:
            df["price"] = pd.to_numeric(df["price"], errors="coerce")
            df = df[df["price"].fillna(-1) > 0]

        # Capitalizar la columna class si existe
        if "class" in df.columns:
            df["class"] = df["class"].astype("string").str.capitalize()

        self.dataframes["products"] = df
        return self

    # PIPELINE PRINCIPAL DE LIMPIEZA 🍎
    def limpiar(self) -> Dict[str, pd.DataFrame]:
        # Ejecuta todas las transformaciones generales y específicas sobre los dataframes.
        dataframes_limpios: Dict[str, pd.DataFrame] = {}

        for name, df in self.dataframes.items():
            # Limpieza general: columnas ya estandarizadas en __init__
            df = self._espacios_string(df)
            df = self._eliminar_duplicados(df)
            dataframes_limpios[name] = df

        # Actualizar self.dataframes antes de limpiezas específicas
        self.dataframes = dataframes_limpios

        # Limpiezas específicas
        self.limpiar_sales()
        self.limpiar_products()

        # Asegurar que siempre se devuelva un dict (no None)
        return self.dataframes