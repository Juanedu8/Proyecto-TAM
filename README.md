# PROTAM

## Predicción de Viabilidad para el Cultivo de Papa en Colombia usando LSTM

Este proyecto desarrolla un sistema inteligente para determinar si es viable sembrar una variedad de papa en un departamento de Colombia utilizando una red neuronal LSTM (Long Short-Term Memory).

El sistema predice el precio futuro de venta a partir del comportamiento histórico del mercado y lo compara con los costos de producción para estimar la utilidad esperada del agricultor.

---

# Objetivo

Desarrollar una herramienta de apoyo para agricultores colombianos que permita estimar la viabilidad económica de sembrar papa según:

- Departamento.
- Variedad.
- Fecha de consulta.
- Precio histórico.
- Costos de producción.

---

# Datasets utilizados

## 1. Precios históricos de la papa

Archivo:

```text
Base_Precios_historica_23_2026 - Base Papa.csv
```

Variables utilizadas:

- fecha
- departamento
- variedad
- precio

---

## 2. Costos de producción

Archivo:

```text
COSTOS_PAPA_DEPTOS - BASE_TOTAL.csv
```

Variables utilizadas:

- AÑO
- MES
- DEPTO
- VARIEDAD
- COSTO TOTAL

---

# Variedades consideradas

- CRIOLLA
- DIACOL CAPIRO
- SUPERIOR

---

# Departamentos considerados

- ANTIOQUIA
- BOYACA
- CAUCA
- CUNDINAMARCA
- NARIÑO
- NORTE DE SANTANDER
- SANTANDER
- TOLIMA
- VALLE

---

# Arquitectura del modelo

El modelo implementado corresponde a una red neuronal LSTM con la siguiente estructura:

```text

Entrada

↓

12 meses × 6 variables

↓

LSTM (64 neuronas)

↓

Dropout (20%)

↓

Dense (32 neuronas, ReLU)

↓

Dense (1 neurona)

↓

Precio futuro

↓

Ingresos esperados

↓

Utilidad esperada

↓

¿Es viable sembrar?

```

---

# Variables de entrada

El modelo utiliza las siguientes variables:

1. Precio.
2. Costo total.
3. Mes.
4. Año.
5. ID del departamento.
6. ID de la variedad.

---

# Entrenamiento

Parámetros utilizados:

- Epochs: 150
- Batch Size: 32
- Optimizador: Adam
- Learning Rate: 0.001
- Función de pérdida: MSE
- Métrica: MAE
- EarlyStopping con paciencia de 20 épocas.
- ReduceLROnPlateau con factor de reducción de 0.5.

---

# Aplicación Web

La aplicación fue desarrollada utilizando Streamlit.

Permite al agricultor ingresar:

- Departamento.
- Variedad.
- Fecha.

y entrega:

- Precio esperado.
- Costo estimado.
- Rendimiento por hectárea.
- Ingresos esperados.
- Utilidad esperada.
- Dictamen de viabilidad.

---

# Estructura del proyecto

```text

PROTAM/

│ README.md

│ modelo_matematico.md

│ app.py

│ requirements.txt

│ modelo_papa.keras

│ scaler.pkl

│ Base_Precios_historica_23_2026 - Base Papa.csv

│ COSTOS_PAPA_DEPTOS - BASE_TOTAL.csv

│

├── kaggle

│ └── protam.ipynb

```

---

# Autor

Juan Eduardo Páez Gálviz

Proyecto académico enfocado en la aplicación de redes neuronales LSTM para el análisis de viabilidad económica del cultivo de papa en Colombia.

