### 🧩 Trigger para registrar productos con más de 200.000 unidades vendidas

#### 📝 Consigna
Crea un **trigger** que registre en una **tabla de monitoreo** cada vez que un producto **supere las 200.000 unidades vendidas acumuladas**.  

El trigger debe activarse **después de insertar una nueva venta** y registrar en la tabla:  
- El **ID del producto**,  
- El **nombre del producto**,  
- La **cantidad total de unidades vendidas**,  
- Y la **fecha** en que se superó el umbral.

---

#### 💻 Script SQL completo
![img.png](IMG/img_11.png)


-----------------------------------------------------------------------------------

### 🧩 Registro de venta y monitoreo de umbral

#### 📝 Consigna
Registra una **venta** correspondiente a:  
- **VendedorID:** 9  
- **ClienteID:** 84  
- **ProductoID:** 103  
- **Cantidad:** 1.876 unidades  
- **Valor:** 1.200 unidades  

Luego, **consulta la tabla de monitoreo**, toma captura de los resultados y realiza un **análisis breve** de lo ocurrido.

---

#### 💻 Salida esperada
![img_1.png](IMG/img_12.png)


#### 🧠 Breve interpretación
Se **guardaron en la tabla de monitoreo** los datos pertinentes cuando el producto **superó el total de 200.000 unidades vendidas**, registrando correctamente:  
- El **ID del producto**  
- El **nombre del producto**  
- La **cantidad total de unidades vendidas**  
- La **fecha** en que se superó el umbral  

Esto confirma que el **trigger funciona correctamente**, activándose automáticamente al superar el umbral establecido.

-----------------------------------------------------------------------------------

### 🧩 Optimización con índices

#### 📝 Consigna
Selecciona **dos consultas** del avance 1 y crea los índices que consideres más adecuados para optimizar su ejecución.  

- Prueba con **índices individuales** y **compuestos**, según la lógica de cada consulta.  
- Vuelve a ejecutar ambas consultas y compara los **tiempos de ejecución** antes y después de aplicar los índices.  
- Describe brevemente el **impacto de los índices** en el rendimiento y en qué tipo de columnas resultan más efectivos para este tipo de operaciones.

---

#### 💻 Consulta 1

![img_2.png](IMG/img_13.png)  
![img_3.png](IMG/img_14.png)

**Tiempos de ejecución:**  
- Sin índices: ~38.7 s  
- Con índices: ~20.5 s  

**Interpretación:**  
- Los índices **mejoraron significativamente** el rendimiento.  
- Resultaron más efectivos en columnas:  
  - Usadas en **joins**: `ProductID`, `CategoryID`  
  - Usadas en **filtros frecuentes o límites**: `Quantity` en combinación con `ProductID`  
  - Usadas en **agrupamientos y agregaciones**: por ejemplo, `LIMIT 5` sobre total  

---

#### 💻 Consulta 2

![img_4.png](IMG/img_15.png)  
![img_5.png](IMG/img_16.png)

**Tiempos de ejecución:**  
- Sin índices: ~21 s  
- Con índices: ~13.5 s  

**Interpretación:**  
- También se observó una **mejora significativa en el rendimiento**.  
- El índice resultó más efectivo en columnas como `CustomerID`, que participa en **operaciones de conteo**.





