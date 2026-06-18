# Modelo Matemático del LSTM

Las redes neuronales LSTM (Long Short-Term Memory) son una variante de las redes neuronales recurrentes (RNN) diseñadas para aprender dependencias a largo plazo en series temporales.

Una celda LSTM está compuesta por tres compuertas principales:

- Forget Gate (Compuerta de Olvido).
- Input Gate (Compuerta de Entrada).
- Output Gate (Compuerta de Salida).

Además, mantiene un estado de memoria interno que permite almacenar información relevante a través del tiempo.

---

# 1. Forget Gate

La compuerta de olvido determina qué información del estado anterior debe conservarse y cuál debe eliminarse.

$$

f_t

=

\sigma

\left(

W_f

[h_{t-1},x_t]

+

b_f

\right)

$$

donde:

- $f_t$ : salida de la compuerta de olvido.
- $x_t$ : entrada actual.
- $h_{t-1}$ : estado oculto anterior.
- $W_f$ : matriz de pesos.
- $b_f$ : vector de sesgos.
- $\sigma$ : función sigmoide.

El resultado toma valores entre:

$$

0 \le f_t \le 1

$$

Un valor cercano a 0 significa olvidar la información, mientras que un valor cercano a 1 significa conservarla.

---

# 2. Input Gate

La compuerta de entrada decide qué nueva información será almacenada en la memoria.

Primero se calcula:

$$

i_t

=

\sigma

\left(

W_i

[h_{t-1},x_t]

+

b_i

\right)

$$

Posteriormente se genera una memoria candidata:

$$

\tilde C_t

=

tanh

\left(

W_C

[h_{t-1},x_t]

+

b_C

\right)

$$

donde:

- $i_t$ : compuerta de entrada.
- $\tilde C_t$ : memoria candidata.
- $W_i$, $W_C$ : matrices de pesos.
- $b_i$, $b_C$ : sesgos.

---

# 3. Actualización del Estado de Memoria

El estado de memoria se actualiza combinando la información antigua y la nueva.

$$

C_t

=

f_t

\odot

C_{t-1}

+

i_t

\odot

\tilde C_t

$$

donde:

- $C_t$ : memoria actual.
- $C_{t-1}$ : memoria anterior.
- $\odot$ : multiplicación elemento a elemento.

Esta ecuación representa la principal ventaja del LSTM: conservar información importante durante largos periodos de tiempo.

---

# 4. Output Gate

La compuerta de salida determina qué información de la memoria será utilizada para producir la salida.

Se calcula mediante:

$$

o_t

=

\sigma

\left(

W_o

[h_{t-1},x_t]

+

b_o

\right)

$$

donde:

- $o_t$ : compuerta de salida.
- $W_o$ : matriz de pesos.
- $b_o$ : sesgo.

---

# 5. Estado Oculto

Finalmente, la salida del LSTM se obtiene mediante:

$$

h_t

=

o_t

\odot

tanh

(C_t)

$$

donde:

- $h_t$ : estado oculto actual.
- $o_t$ : salida de la compuerta de salida.
- $C_t$ : estado de memoria.

El estado oculto $h_t$ corresponde a la información que se transmite hacia el siguiente instante temporal y hacia las capas posteriores de la red.

---

# Resumen Matemático

Las ecuaciones fundamentales del LSTM son:

$$

f_t

=

\sigma

\left(

W_f

[h_{t-1},x_t]

+

b_f

\right)

$$

$$

i_t

=

\sigma

\left(

W_i

[h_{t-1},x_t]

+

b_i

\right)

$$

$$

\tilde C_t

=

tanh

\left(

W_C

[h_{t-1},x_t]

+

b_C

\right)

$$

$$

C_t

=

f_t

\odot

C_{t-1}

+

i_t

\odot

\tilde C_t

$$

$$

o_t

=

\sigma

\left(

W_o

[h_{t-1},x_t]

+

b_o

\right)

$$

$$

h_t

=

o_t

\odot

tanh

(C_t)

$$

Estas ecuaciones constituyen el fundamento matemático de la arquitectura LSTM implementada en este proyecto para la predicción del precio de la papa y la evaluación de la viabilidad económica del cultivo.
