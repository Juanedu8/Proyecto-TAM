# Modelo Matemático del Sistema LSTM

Este documento presenta el fundamento matemático utilizado para la predicción del precio de la papa mediante redes neuronales LSTM.

---

# 1. Escalamiento Min-Max

Antes del entrenamiento, las variables fueron normalizadas mediante:

$$

X_{norm}
=
\frac
{
X-X_{min}
}
{
X_{max}-X_{min}
}

$$

donde:

- $X$ es el valor original.
- $X_{min}$ es el mínimo del conjunto.
- $X_{max}$ es el máximo del conjunto.

El objetivo es llevar las variables al rango:

$$

0 \le X \le 1

$$

---

# 2. Compuerta de Olvido (Forget Gate)

Determina qué información del pasado debe olvidarse.

$$

f_t

=
\sigma

(

W_f

[h_{t-1},x_t]

+b_f

)

$$

donde:

- $x_t$ : entrada actual.
- $h_{t-1}$ : estado oculto anterior.
- $W_f$ : matriz de pesos.
- $b_f$ : sesgo.
- $\sigma$ : función sigmoide.

---

# 3. Compuerta de Entrada (Input Gate)

Determina qué información nueva almacenar.

$$

i_t

=

\sigma

(

W_i

[h_{t-1},x_t]

+b_i

)

$$

---

# 4. Estado de Memoria

La memoria se actualiza mediante:

$$

C_t

=

f_tC_{t-1}

+

i_t\tilde C_t

$$

donde:

- $C_t$ : memoria actual.
- $C_{t-1}$ : memoria anterior.
- $\tilde C_t$ : memoria candidata.

---

# 5. Compuerta de Salida

Controla la información que se enviará como salida.

$$

o_t

=

\sigma

(

W_o

[h_{t-1},x_t]

+b_o

)

$$

---

# 6. Estado Oculto

La salida del LSTM se calcula mediante:

$$

h_t

=

o_t

\tanh(C_t)

$$

---

# 7. Función de Pérdida

El entrenamiento utiliza el Error Cuadrático Medio:

$$

MSE

=

\frac{1}{n}

\sum_{i=1}^{n}

(y_i-\hat y_i)^2

$$

donde:

- $y_i$ : valor real.
- $\hat y_i$ : valor predicho.

---

# 8. Error Absoluto Medio

Como métrica de evaluación se emplea:

$$

MAE

=

\frac{1}{n}

\sum_{i=1}^{n}

|y_i-\hat y_i|

$$

---

# 9. Optimizador Adam

El modelo fue entrenado utilizando el optimizador Adam con:

$$

Learning\ Rate

=

0.001

$$

Adam combina:

- Momentum.
- RMSProp.
- Actualización adaptativa del learning rate.

Esto permite una convergencia más rápida y estable.

---

# 10. Arquitectura Implementada

La arquitectura final fue:

```text

Entrada

↓

12 meses × 6 variables

↓

LSTM (64 neuronas)

↓

Dropout (20%)

↓

Dense (32 neuronas)

↓

Dense (1 neurona)

↓

Precio futuro

```

El modelo recibe los últimos 12 meses de información y predice el precio del siguiente periodo.
