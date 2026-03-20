

import streamlit as st
import pandas as pd
from joblib import load
import numpy as np

# 1. Cargar el modelo (Asegúrate de que el nombre coincida con tu archivo exportado)
# clf = load('modelo_desnutricion.joblib')

# 2. Configuración de la página
st.set_page_config(page_title="Predictor de Desnutrición Infantil", layout="wide")

# 3. Título y descripción
st.title("Sistema de Clasificación de Desnutrición Crónica Infantil")
st.markdown("""
Esta aplicación utiliza un modelo de Machine Learning para predecir la probabilidad de desnutrición crónica 
en niños basándose en factores demográficos, de salud y socioeconómicos.
""")
st.markdown("---")

# 4. Definición de opciones para variables categóricas
opciones_sexo = {1: "Hombre", 2: "Mujer"}
opciones_area = {1: "Urbana", 2: "Rural"}
opciones_anemia = {4: "Sin anemia", 3: "Leve", 2: "Moderada", 1: "Severa"}
opciones_tamanio = {9: "Sin inform.", 3: "Promedio o mayor", 2: "Menor que el promedio", 1: "Muy Pequeño"}
opciones_educacion = {1: "Sin educación/Primaria", 2: "Secundaria", 3: "Superior"}
opciones_proteina = {0: "No consume", 1: "Sí consume"}

# 5. Formulario de entrada de datos
with st.form("form_desnutricion"):
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Datos del Niño")
        sexo = st.selectbox("Sexo del niño", options=list(opciones_sexo.keys()), format_func=lambda x: opciones_sexo[x])
        gedad_ninio = st.number_input("Grupo de edad del niño (meses)", min_value=0, max_value=60, value=12)
        tamanio_nacer = st.selectbox("Tamaño al nacer", options=list(opciones_tamanio.keys()), format_func=lambda x: opciones_tamanio[x])
        duracion_lactancia = st.number_input("Duración lactancia (meses)", min_value=0, max_value=48, value=6)

    with col2:
        st.subheader("Datos de la Madre")
        gedad_madre = st.number_input("Edad de la madre", min_value=12, max_value=60, value=25)
        talla_madre = st.number_input("Talla de la madre (cm)", min_value=100.0, max_value=200.0, value=155.0, step=0.1)
        educacion_madre = st.selectbox("Nivel educativo madre", options=list(opciones_educacion.keys()), format_func=lambda x: opciones_educacion[x])

    with col3:
        st.subheader("Entorno y Salud")
        area = st.selectbox("Área de residencia", options=list(opciones_area.keys()), format_func=lambda x: opciones_area[x])
        nivel_anemia = st.selectbox("Nivel de anemia", options=list(opciones_anemia.keys()), format_func=lambda x: opciones_anemia[x])
        proteina_animal = st.selectbox("Consumo proteína animal", options=list(opciones_proteina.keys()), format_func=lambda x: opciones_proteina[x])

    # Botón de envío
    enviar = st.form_submit_button("Realizar Diagnóstico")

# 6. Lógica de Predicción
if enviar:
    # Crear el DataFrame con el orden exacto de variables que espera tu modelo
    data_input = pd.DataFrame({
        'sexo_ninio': [sexo],
        'area': [area],
        'gedad_madre': [gedad_madre],
        'talla_madre': [talla_madre],
        'nivel_anemia': [nivel_anemia],
        'tamanio_nacer': [tamanio_nacer],
        'proteina_animal': [proteina_animal],
        'duracion_lactancia': [duracion_lactancia],
        'educacion_madre': [educacion_madre],
        'gedad_ninio': [gedad_ninio]
    })

    try:
        # Predicción de probabilidades
        # probabilities = clf.predict_proba(data_input)[0]
        # class_pred = np.argmax(probabilities)
        
        # Simulación de resultado para fines visuales (reemplazar con clf al conectar modelo)
        class_pred = 1 # Supongamos 1 = Desnutrido
        prob = 0.85

        if class_pred == 1:
            resultado = "ALTO RIESGO: Desnutrición Crónica Detectada"
            color = "#ff4b4b" # Rojo
        else:
            resultado = "BAJO RIESGO: Sin Desnutrición Crónica"
            color = "#28a745" # Verde

        # Mostrar resultado
        st.markdown(f"""
            <div style="background-color: {color}; padding: 20px; border-radius: 10px; text-align: center;">
                <h2 style="color: white; margin: 0;">{resultado}</h2>
                <p style="color: white; font-size: 1.2em; margin-top: 10px;">
                    Probabilidad estimada: {prob:.2%}
                </p>
            </div>
        """, unsafe_allow_html=True)

    except NameError:
        st.error("Error: El archivo del modelo '.joblib' no ha sido cargado correctamente.")

# 7. Instrucciones para ejecución
st.sidebar.info("""
**Instrucciones:**
1. Ingrese los datos solicitados en el formulario.
2. Haga clic en 'Realizar Diagnóstico'.
3. El modelo clasificará la variable **desn_cro**.
""")


#Cambios Clave Realizados:
#Variables Específicas: Se incluyeron las 10 variables solicitadas (sexo_ninio, area, gedad_madre, etc.).

#Interfaz en 3 Columnas: Dado que son más variables que en el ejemplo original, se organizaron en 3 columnas para evitar que el usuario tenga que hacer #demasiado scroll.

#Mapeo de Categorías: Se agregaron diccionarios (opciones_sexo, opciones_anemia, etc.) para que el usuario elija nombres (Ej: "Urbana") pero el modelo #reciba números (Ej: 1).

#Visualización de Resultados: Se mejoró el cuadro de respuesta con colores CSS más modernos y legibles.

#Pasos para el Despliegue:
#Entorno: Asegúrate de tener instalado joblib, pandas, numpy y streamlit.

#Archivo del Modelo: Cambia la línea clf = load('...') por el nombre real de tu archivo de modelo entrenado.

#Ejecución: Ejecuta en la terminal:
#streamlit run app_desnutricion.py