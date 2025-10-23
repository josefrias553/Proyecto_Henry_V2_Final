# Proyecto Módulo 1 - ETL y Preparación de Datos

## 🧩 Descripción del proyecto

Este proyecto tiene como objetivo realizar un **pipeline ETL** desde datos crudos (`raw`) hasta datos procesados (`bronze`) semi listos para análisis y uno listo para **Machine Learning** (`ml`).

Cabe recalcar que, debido al peso de la carpeta data, no fue posible subirla al repositorio de GitHub, por lo que se encuentra excluida del mismo.

---

## 🗂 Estructura de carpetas
```
Modulo_1/
├─ data/
│  ├─ raw/           # Archivos CSV originales
│  │  ├─ categories.csv
│  │  ├─ cities.csv
│  │  └─ ...
│  ├─ bronze/        # Archivos Parquet limpios generados por ETL
│  │  ├─ categories.parquet
│  │  ├─ cities.parquet
│  │  └─ ...
│  └─ ml/            # Dataset listo para Machine Learning
├─ docs/
│  ├─ README_SQL.md
│  ├─ 1_carga_y_exploracion.md
│  ├─ 2_automatizacion_y_optimizacion.md
│  └─ IMG/           # Imágenes usadas en la documentación
├─ notebooks/
│  └─ Analisis.ipynb # Notebook para análisis y generación de dataset ML
├─ SQL/
│  ├─ creacion_tablas_inserts.sql
│  ├─ queries_analisis.sql
│  └─ triggers_indices.sql
├─ src/
│  ├─ extract.py
│  ├─ transform.py
│  ├─ load.py
│  ├─ main.py
│  ├─ logging_config.py
│  └─ config.py
├─ README.md         # Este archivo
└─ requirements.txt  # Dependencias del proyecto
```

---

## 🧠 Flujo ETL

1. **Extracción (`extract.py`)**  
   - Se leen todos los archivos `.csv` de la carpeta `data/raw` usando el método `from_directory` de su respectivo módulo.  
   - Cada archivo se carga en un **DataFrame de Pandas**, y todos los DataFrames se almacenan en un **diccionario** donde la clave es el nombre del archivo (sin extensión) y el valor es el DataFrame correspondiente.

2. **Transformación (`transform.py`)**  
   - Limpieza general: estandarización de nombres de columnas, eliminación de duplicados y espacios extra.  
   - Conversión de tipos: fechas y numéricos según columnas específicas.  
   - Limpieza específica por tabla:
     - `sales`: eliminación de registros con claves nulas, eliminación de columna `totalprice`, conversión de fechas.
     - `products`: eliminación de precios inválidos, capitalización de la columna `class`.
     - `employees`: conversión de fechas.

3. **Carga (`load.py`)**  
   - Los DataFrames limpios se guardan en **Parquet** dentro de `data/bronze`.
   - Cada tabla genera un archivo `.parquet` con el mismo nombre que la tabla.

---

## 📊 Notebooks y preparación para ML

- **`notebooks/Analisis.ipynb`**:  
  - Carga los archivos `.parquet` de `bronze`.
  - Realiza análisis exploratorio y feature engineering.
  - Genera un **dataset listo para ML**, que se guardó en `data/ml/` como `.parquet`.

---

## 📂 SQL
 
- **`SQL/queries_analisis.sql`** → Consultas SQL utilizadas en la exploración y análisis.  
- **`SQL/triggers_indices.sql`** → Automatización y optimización: triggers, inserciones de prueba e índices. 
- **`SQL/creacion_tablas_inserts.sql`** → Creación de tabla de monitoreo e inserts a esa tabla. 

Los archivos `.md` en `docs/` documentan estos procesos con resultados y gráficos.

---

## 💾 Herramientas utilizadas

- **Motor de base de datos:** MySQL  
- **Cliente SQL:** DBeaver  
- **Python:** Pandas, PyArrow, MatPlotLib, 
- **Notebooks:** Jupyter  
- **Formato de datos:** CSV (raw) → Parquet (bronze/ml)

---

## 📷 Imágenes

Todas las imágenes utilizadas en la documentación se encuentran en `docs/IMG/` y se referencian desde los archivos `.md`.

---

## 🔗 Flujo resumido de datos

```text
raw CSV (data/raw)
      ↓ extract.py
DataFrames limpios (memoria)
      ↓ transform.py
Bronze Parquet (data/bronze)
      ↓ notebooks/Analisis.ipynb
ML Dataset Parquet (data/ml)
```

---

## 📝 Notas adicionales


- El pipeline ETL es **modular**, permitiendo agregar nuevas transformaciones o validaciones fácilmente.
