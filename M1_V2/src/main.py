import logging
from pathlib import Path
from typing import Dict

from extract import Extract
from transform import Transform
from load import Load
from config import DATA_RAW, DATA_PROCESSED
from logging_config import configure_logging, get_logger

# Configurar logging una sola vez
configure_logging(level=logging.INFO)
logger = get_logger(__name__)

def _validate_dataframes_dict(dfs) -> Dict[str, "pandas.DataFrame"]:
    # Asegura que el extractor devolvió un dict con DataFrames y normaliza keys a minúsculas.
    if not isinstance(dfs, dict):
        raise TypeError("Extract.from_directory() debe devolver un dict {table_name: DataFrame}.")
    normalized = {}
    for k, v in dfs.items():
        normalized[str(k).strip().lower()] = v
    return normalized

def _ensure_output_dir(path: str) -> Path:
    p = Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p

def main():
    logger.info("Inicio del pipeline ETL")

    try:
        # 1 Extracción 🍎
        logger.info("Extrayendo datos desde: %s", DATA_RAW)
        extractor = Extract(DATA_RAW)
        raw_dfs = extractor.from_directory()
        raw_dfs = _validate_dataframes_dict(raw_dfs)
        logger.info("Tablas extraídas: %s", ", ".join(sorted(raw_dfs.keys())))

        # 2 Transformación 🍎
        logger.info("Inicializando transformaciones")
        transformer = Transform(raw_dfs)

        # Conversión de tipos (nombres de tablas en minúsculas, fechas, espacios)
        transformer.convertir_fechas({
            "sales": ["salesdate"],
            "employees": ["hiredate", "birthdate"],
        })

        transformer.convertir_numericos({
            "sales": ["quantity"],
            "products": ["price"],
        })

        logger.info("Aplicando limpieza y transformaciones específicas")
        dataframes_limpios = transformer.limpiar()

        # Validación estricta del resultado de la limpieza
        if dataframes_limpios is None:
            logger.error("transformer.limpiar() devolvió None. Abortando pipeline.")
            raise RuntimeError("Transform.limpiar() devolvió None")

        if not isinstance(dataframes_limpios, dict):
            logger.error("transformer.limpiar() no devolvió un dict. Tipo recibido: %s", type(dataframes_limpios))
            raise TypeError("Transform.limpiar() debe devolver un dict[str, pd.DataFrame]")

        if len(dataframes_limpios) == 0:
            logger.error("transformer.limpiar() devolvió un dict vacío. Abortando pipeline.")
            raise RuntimeError("No hay dataframes procesados para persistir")

        # Mostrar resumen rápido (primeras filas) de cada tabla procesada
        for name, df in dataframes_limpios.items():
            try:
                logger.info("Tabla procesada: %s — filas: %d columnas: %d", name, len(df), df.shape[1])
                logger.debug("Preview %s:\n%s", name, df.head(3).to_string(index=False))
            except Exception:
                logger.warning("No se pudo mostrar preview de la tabla %s", name)

        # 3 Carga 🍎
        logger.info("Preparando carpeta de salida: %s", DATA_PROCESSED)
        _ensure_output_dir(DATA_PROCESSED)
        loader = Load(DATA_PROCESSED)

        logger.info("Guardando dataframes procesados en parquet")
        loader.to_parquet(dataframes_limpios)
        logger.info("ETL completado correctamente")

    except Exception as exc:
        logger.exception("Pipeline ETL falló: %s", exc)
        raise

if __name__ == "__main__":
    main()