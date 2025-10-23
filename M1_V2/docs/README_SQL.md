## 🧩 Descripción del proceso

Primero se **crearon las tablas** con sus respectivas **relaciones** utilizando **DBeaver** y **MySQL** como motor de base de datos.  
Posteriormente, se **cargaron los archivos `.csv`** en las tablas correspondientes.

---

## 🧠 Desarrollo de los scripts

Se desarrollaron los **scripts SQL** en función de las **preguntas de negocio** a responder.  
Durante el proceso se detectaron algunas **columnas con valores atípicos o inconsistentes**, aunque no eran relevantes para las consultas planteadas.

---

## ⚠️ Observaciones

- En la tabla **`sales`** se registran ventas con un **`ProductID`** que **no existe en la tabla `products`**.  
- Esta inconsistencia **no afectó los resultados finales** obtenidos en el análisis.  

---

## 📂 Estructura de archivos

En la misma carpeta donde se encuentra este `readme_sql.md`, hay otros archivos **.md** que documentan el proceso completo del proyecto SQL:

### `1_carga_y_exploracion.md`
Contiene el proceso de **carga y análisis inicial** de los datos.  
Su estructura es la siguiente:

1. **Preguntas de negocio** a responder.  
2. **Breve interpretación** de cada pregunta.  
3. **Script SQL completo** utilizado para resolverla.  
4. **Outputs o resultados** obtenidos de las consultas.

---

### `2_automatizacion_y_optimizacion.md`
Incluye los procesos de **automatización** y **mejora del rendimiento**.  
En este archivo se documenta:

- La **creación de una tabla de monitoreo**.  
- La **implementación de un trigger** sobre la tabla **`sales`**.  
- Un **insert de prueba** en la tabla **`sales`** para validar el trigger.  
- La **creación de índices** para **optimizar las consultas** del archivo anterior (`1_carga_y_exploracion.md`).

---

## 💾 Herramientas utilizadas

- **Motor de base de datos:** MySQL  
- **Cliente SQL:** DBeaver  
- **Fuente de datos:** Archivos `.csv`  