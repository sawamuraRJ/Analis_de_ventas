# 📊 Sales & Profitability Analytics

![Power BI](https://img.shields.io/badge/Power%20BI-Analytics-yellow)
![Excel](https://img.shields.io/badge/Excel-Data%20Analysis-green)
![DAX](https://img.shields.io/badge/DAX-Measures-blue)
![Power Query](https://img.shields.io/badge/Power%20Query-ETL-orange)

## 📌 Descripción

**Sales & Profitability Analytics** es un proyecto de análisis de datos desarrollado con **Microsoft Excel y Power BI**, cuyo objetivo es analizar el desempeño de ventas y rentabilidad de una empresa.

El proyecto transforma datos de ventas en información útil para apoyar la toma de decisiones, utilizando procesos de **limpieza, transformación, modelado y visualización de datos**.

El análisis se enfoca principalmente en:

* 💰 Ventas
* 📈 Rentabilidad
* 📊 Márgenes
* 👥 Clientes
* 📦 Productos
* 🌎 Regiones
* 📅 Evolución temporal

---

## 🎯 Objetivos

Los principales objetivos del proyecto son:

1. Analizar el comportamiento de las ventas.
2. Identificar los productos y clientes con mejor desempeño.
3. Analizar la rentabilidad y los márgenes.
4. Identificar oportunidades de mejora.
5. Crear indicadores clave de desempeño (KPIs).
6. Construir un dashboard interactivo en Power BI.
7. Transformar datos en información útil para la toma de decisiones.

---

## 🛠️ Herramientas utilizadas

| Herramienta         | Uso                                  |
| ------------------- | ------------------------------------ |
| **Microsoft Excel** | Exploración y análisis inicial       |
| **Power Query**     | Limpieza y transformación de datos   |
| **Power BI**        | Visualización y dashboard            |
| **DAX**             | Creación de medidas e indicadores    |
| **GitHub**          | Control y documentación del proyecto |

---

## 🔄 Flujo del proyecto

```text
Datos externos
      ↓
   Microsoft Excel
      ↓
Exploración de datos
      ↓
Limpieza y transformación
      ↓
    Power Query
      ↓
   Modelo de datos
      ↓
      DAX
      ↓
    Power BI
      ↓
 Dashboard interactivo
      ↓
 Business Insights
```

---

## 📂 Estructura del proyecto

```text
Sales-Profitability-Analytics/
│
├── data/
│   ├── raw/
│   │   └── sales_data.xlsx
│   │
│   └── processed/
│       └── sales_clean.xlsx
│
├── excel/
│   └── data_cleaning.xlsx
│
├── powerbi/
│   └── Sales_Profitability_Analytics.pbix
│
├── images/
│   └── dashboard.png
│
├── documentation/
│   └── business_insights.md
│
└── README.md
```

> Los archivos y resultados se irán actualizando a medida que avance el proyecto.

---

# 📊 Análisis

## KPIs principales

El dashboard permitirá analizar indicadores como:

* **Ventas Totales**
* **Costo Total**
* **Utilidad**
* **Margen de Utilidad (%)**
* **Número de Clientes**
* **Cantidad de Productos**
* **Unidades Vendidas**
* **Crecimiento de Ventas**

### Ejemplo de medidas DAX

```DAX
Ventas Totales =
SUM(Sales[Sales])
```

```DAX
Costo Total =
SUM(Sales[Cost])
```

```DAX
Utilidad =
[Ventas Totales] - [Costo Total]
```

```DAX
Margen % =
DIVIDE(
    [Utilidad],
    [Ventas Totales],
    0
)
```

> Las medidas definitivas se documentarán después de construir el modelo de datos.

---

# 📈 Dashboard

El dashboard estará dividido en diferentes secciones para facilitar el análisis.

## 1. Executive Overview

Vista general del desempeño de la empresa.

Indicadores:

* Ventas
* Utilidad
* Margen
* Clientes
* Productos
* Evolución temporal

## 2. Product Analysis

Análisis del desempeño de los productos.

Se analizará:

* Productos con mayores ventas
* Productos más rentables
* Categorías
* Ventas vs. utilidad
* Productos con bajo margen

## 3. Customer & Regional Analysis

Análisis de clientes y regiones.

Se analizará:

* Principales clientes
* Ventas por región
* Rentabilidad por región
* Distribución de ventas
* Segmentación de clientes

---

# 🧠 Business Questions

El proyecto busca responder preguntas como:

### Ventas

* ¿Cuál es el total de ventas?
* ¿Cómo evolucionan las ventas a través del tiempo?
* ¿Qué períodos presentan mayor crecimiento?

### Productos

* ¿Qué productos generan más ingresos?
* ¿Qué productos generan mayor utilidad?
* ¿Qué productos tienen un margen bajo?

### Clientes

* ¿Cuáles son los clientes más importantes?
* ¿Qué clientes generan mayor rentabilidad?
* ¿Cómo se distribuyen las ventas entre clientes?

### Regiones

* ¿Qué regiones tienen mayores ventas?
* ¿Qué regiones son más rentables?
* ¿Existe alguna región con alto volumen de ventas pero bajo margen?

---

# 🔍 Proceso de limpieza de datos

Antes de realizar el análisis, los datos serán procesados mediante **Excel y Power Query**.

Las principales tareas incluyen:

* Revisión de valores nulos
* Eliminación de registros duplicados
* Corrección de tipos de datos
* Estandarización de nombres
* Revisión de valores inconsistentes
* Transformación de columnas
* Creación de columnas calculadas
* Validación de los datos

---

# 🏗️ Modelo de datos

Se utilizará un modelo de datos estructurado para facilitar el análisis en Power BI.

Modelo conceptual:

```text
                 DimDate
                    │
                    │
DimProduct ──── FactSales ──── DimCustomer
                    │
                    │
                 DimRegion
```

La tabla de hechos contendrá las transacciones de ventas, mientras que las tablas dimensionales permitirán analizar la información desde diferentes perspectivas.

---

# 📊 Visualizaciones

El dashboard podrá incluir:

* 📌 Cards de KPIs
* 📈 Gráficos de líneas
* 📊 Gráficos de barras
* 🍩 Gráficos de distribución
* 🌎 Mapas
* 📋 Tablas y matrices
* 🎚️ Segmentadores
* 🔎 Filtros interactivos

---

# 💡 Insights

Esta sección se actualizará una vez finalizado el análisis.

Algunos ejemplos del tipo de conclusiones que se buscarán:

> **Insight 1:** Identificar qué categoría genera la mayor contribución a las ventas.

> **Insight 2:** Detectar productos con alto volumen de ventas pero bajo margen de utilidad.

> **Insight 3:** Identificar las regiones con mejor desempeño financiero.

> **Insight 4:** Determinar los clientes que generan mayor valor para la empresa.

Las conclusiones finales estarán basadas en los resultados obtenidos del dataset.

---

# 📷 Dashboard Preview

> Esta sección será actualizada con una captura del dashboard final.

![Dashboard](images/dashboard.png)

---

# 📚 Aprendizajes

Durante el desarrollo del proyecto se aplicarán y reforzarán conocimientos de:

* Limpieza de datos
* Excel
* Power Query
* Modelado de datos
* Relaciones entre tablas
* DAX
* KPIs
* Data Visualization
* Business Intelligence
* Análisis de datos
* Storytelling con datos

---

# 🚀 Próximos pasos

* [ ] Obtener dataset
* [ ] Explorar los datos
* [ ] Limpiar datos en Excel
* [ ] Transformar datos con Power Query
* [ ] Crear modelo de datos
* [ ] Crear medidas DAX
* [ ] Diseñar dashboard
* [ ] Analizar resultados
* [ ] Documentar insights
* [ ] Añadir capturas del dashboard
* [ ] Publicar proyecto en GitHub
* [ ] Compartir proyecto en LinkedIn

---

# 👩‍💻 Autor

**Patricia del Pilar Rebatta Jeri**

Proyecto desarrollado como parte de mi portafolio de **Data Analytics y Business Intelligence**.

### Tecnologías

`Excel` · `Power Query` · `Power BI` · `DAX` · `GitHub`

---

⭐ Si este proyecto te resulta interesante, considera darle una estrella al repositorio.
