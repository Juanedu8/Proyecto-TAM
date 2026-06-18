# Modelo Matemático del LSTM

Las redes neuronales LSTM (Long Short-Term Memory) son una variante de las redes neuronales recurrentes (RNN) diseñadas para aprender dependencias a largo plazo en series temporales.

Una celda LSTM está compuesta por:

- Compuerta de olvido (Forget Gate).
- Compuerta de entrada (Input Gate).
- Estado de memoria.
- Compuerta de salida (Output Gate).

---

## 1. Compuerta de Olvido

La compuerta de olvido determina qué información del estado anterior debe conservarse.

$$
f_t=\sigma\left(W_f[h_{t-1},x_t]+b_f\right)
$$

Donde:

- $f_t$: salida de la compuerta de olvido.
- $x_t$: entrada actual.
- $h_{t-1}$: estado oculto anterior.
- $W_f$: matriz de pesos.
- $b_f$: sesgo.
- $\sigma$: función sigmoide.

La función sigmoide está definida como:

$$
\sigma(x)=\frac{1}{1+e^{-x}}
$$

Su salida está entre:

$$
0\leq f_t\leq1
$$

---

## 2. Compuerta de Entrada

Determina qué nueva información se almacenará.

Primero se calcula:

$$
i_t=\sigma\left(W_i[h_{t-1},x_t]+b_i\right)
$$

Luego se calcula una memoria candidata:

$$
\tilde{C}_t=\tanh\left(W_C[h_{t-1},x_t]+b_C\right)
$$

Donde:

- $i_t$: compuerta de entrada.
- $\tilde{C}_t$: memoria candidata.
- $W_i$ y $W_C$: matrices de pesos.
- $b_i$ y $b_C$: sesgos.

---

## 3. Actualización del Estado de Memoria

El estado de memoria se actualiza mediante:

$$
C_t=f_t\odot C_{t-1}+i_t\odot \tilde{C}_t
$$

Donde:

- $C_t$: memoria actual.
- $C_{t-1}$: memoria anterior.
- $\odot$: multiplicación elemento a elemento.

Esta ecuación permite conservar información importante durante largos periodos de tiempo.

---

## 4. Compuerta de Salida

La compuerta de salida decide qué parte de la memoria se utilizará como salida.

$$
o_t=\sigma\left(W_o[h_{t-1},x_t]+b_o\right)
$$

Donde:

- $o_t$: compuerta de salida.
- $W_o$: matriz de pesos.
- $b_o$: sesgo.

---

## 5. Estado Oculto

Finalmente, la salida del LSTM se obtiene mediante:

$$
h_t=o_t\odot\tanh(C_t)
$$

Donde:

- $h_t$: estado oculto actual.
- $o_t$: salida de la compuerta de salida.
- $C_t$: estado de memoria.

El estado oculto $h_t$ es la información que se transmite al siguiente instante temporal y a las capas posteriores de la red.

---

# Resumen de ecuaciones

$$
f_t=\sigma\left(W_f[h_{t-1},x_t]+b_f\right)
$$

$$
i_t=\sigma\left(W_i[h_{t-1},x_t]+b_i\right)
$$

$$
\tilde{C}_t=\tanh\left(W_C[h_{t-1},x_t]+b_C\right)
$$

$$
C_t=f_t\odot C_{t-1}+i_t\odot\tilde{C}_t
$$

$$
o_t=\sigma\left(W_o[h_{t-1},x_t]+b_o\right)
$$

$$
h_t=o_t\odot\tanh(C_t)
$$

Estas ecuaciones constituyen el fundamento matemático del modelo LSTM implementado en este proyecto para la predicción del precio de la papa.
