import streamlit as st

import pandas as pd

import numpy as np

import joblib

from tensorflow.keras.models import load_model

modelo=load_model(

'modelo_papa.keras'

)


scaler=joblib.load(

'scaler.pkl'

)


df_precios=pd.read_csv(

'Base_Precios_historica_23_2026 - Base Papa (1).csv'

)


df_costos=pd.read_csv(

'COSTOS_PAPA_DEPTOS - BASE_TOTAL.csv'

)


depto_dict={

'ANTIOQUIA':0,

'BOYACA':1,

'CAUCA':2,

'CUNDINAMARCA':3,

'NARIÑO':4,

'NORTE DE SANTANDER':5,

'SANTANDER':6,

'TOLIMA':7,

'VALLE':8

}



variedad_dict={

'CRIOLLA':0,

'DIACOL CAPIRO':1,

'SUPERIOR':2

}



rendimientos={

'CRIOLLA':14000,

'DIACOL CAPIRO':30000,

'SUPERIOR':25000

}


def limpiar_numero(x):

    return float(

        str(x)

        .replace('$','')

        .replace('.','')

        .replace(',','')

        .strip()

    )

# Convertir fecha

df_precios['fecha'] = pd.to_datetime(
    df_precios['fecha3'],
    dayfirst=True
)

# Limpiar departamento

df_precios['departamento'] = (
    df_precios['departamento']
    .str.upper()
    .str.strip()
)

# Limpiar variedad

df_precios['variedad'] = (
    df_precios['variedad']
    .str.upper()
    .str.replace(' LIMPIA', '', regex=False)
    .str.strip()
)

# Conservar solamente las variedades del modelo

df_precios = df_precios[
    df_precios['variedad'].isin(
        [
            'CRIOLLA',
            'DIACOL CAPIRO',
            'SUPERIOR'
        ]
    )
]

# Limpiar departamento

df_costos['DEPTO'] = (
    df_costos['DEPTO']
    .str.upper()
    .str.strip()
)

# Limpiar variedad

df_costos['VARIEDAD'] = (
    df_costos['VARIEDAD']
    .str.upper()
    .str.strip()
)

# Limpiar costo total

df_costos['COSTO TOTAL'] = (

    df_costos['COSTO TOTAL']

    .astype(str)

    .str.replace('$','', regex=False)

    .str.replace('.','', regex=False)

    .str.replace(',','', regex=False)

    .str.strip()

)

df_costos['COSTO TOTAL'] = pd.to_numeric(

    df_costos['COSTO TOTAL'],

    errors='coerce'

)


def evaluar_viabilidad(departamento,variedad,fecha):

    df=df_precios[

        (df_precios['departamento']==departamento)

        &

        (df_precios['variedad']==variedad)

    ].copy()


    df=df.sort_values('fecha')


    # Usar la fecha seleccionada

    fecha=pd.to_datetime(fecha)


    df=df[

        df['fecha']<fecha

    ]


    ultimos=df.tail(12)


    if len(ultimos)<12:

        return None


    costo=df_costos[

        (df_costos['DEPTO']==departamento)

        &

        (df_costos['VARIEDAD']==variedad)

    ]


    costo=costo['COSTO TOTAL'].mean()


    secuencia=[]


    for _,fila in ultimos.iterrows():

        secuencia.append([

            fila['precio'],

            costo,

            fila['fecha'].month,

            fila['fecha'].year,

            depto_dict[departamento],

            variedad_dict[variedad]

        ])


    secuencia=np.array(secuencia)


    secuencia=scaler.transform(

        secuencia

    )


    secuencia=secuencia.reshape(

        1,

        12,

        6

    )


    pred=modelo.predict(

        secuencia,

        verbose=0

    )


    aux=np.zeros((1,6))


    aux[0,0]=pred[0,0]


    precio=scaler.inverse_transform(

        aux

    )[0,0]


    rendimiento=rendimientos[variedad]


    ingresos=precio*rendimiento


    utilidad=ingresos-costo


    viable=utilidad>0


    print("Precio:", precio)
    print("Costo:", costo)
    print("Rendimiento:", rendimiento)
    print("Ingresos:", ingresos)
    print("Utilidad:", utilidad)

    return (

        precio,

        costo,

        rendimiento,

        ingresos,

        utilidad,

        viable

    )







st.title(

"Sistema de Viabilidad para Cultivo de Papa"

)


departamento=st.selectbox(

"Seleccione el departamento",

[

'ANTIOQUIA',

'BOYACA',

'CAUCA',

'CUNDINAMARCA',

'NARIÑO',

'NORTE DE SANTANDER',

'SANTANDER',

'TOLIMA',

'VALLE'

]

)



variedad=st.selectbox(

"Seleccione la variedad",

[

'CRIOLLA',

'DIACOL CAPIRO',

'SUPERIOR'

]

)



fecha=st.date_input(

"Seleccione la fecha"

)



st.write(

departamento

)

st.write(

variedad

)

st.write(

fecha

)



if st.button("Evaluar"):


    resultado=evaluar_viabilidad(

        departamento,

        variedad,

        fecha

    )


    if resultado is None:

        st.error(

        "No existen suficientes datos históricos."

        )


    else:

        precio, costo, rendimiento, ingresos, utilidad, viable = resultado

        st.subheader("Resultados")

        st.write(
            f"Precio esperado: ${precio:,.0f} COP/kg"
        )

        st.write(
            f"Costo estimado: ${costo:,.0f} COP"
        )

        st.write(
            f"Rendimiento esperado: {rendimiento:,} kg/Ha"
        )

        st.write(
            f"Ingresos esperados: ${ingresos:,.0f} COP"
        )

        st.write(
            f"Utilidad esperada: ${utilidad:,.0f} COP"
        )

        if viable:

            st.success(
                "✅ ES VIABLE SEMBRAR"
            )

        else:

            st.error(
                "❌ NO ES VIABLE SEMBRAR"
            )

