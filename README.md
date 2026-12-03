# Esperanza de vida en el mundo (2000-2015)

Dashboard interactivo hecho con Streamlit para la Tarea 4 del curso Programación para el análisis de datos (203008069) de la UNAD.

## Descripción

El proyecto presenta los resultados del análisis exploratorio de datos (EDA) que se hizo en la Tarea 3. El análisis revisa cómo cambia la esperanza de vida entre los países desarrollados y los países en desarrollo, y qué relación tiene con los años de escolaridad de la población.

Se usó el dataset Life Expectancy (WHO), publicado en Kaggle con datos de la Organización Mundial de la Salud y de las Naciones Unidas. Tiene 2938 registros de 193 países entre 2000 y 2015, con 22 variables de salud, economía y educación. Se eligió porque combina una variable categórica clara (el grupo del país) con varias numéricas, lo que permite comparar grupos y aplicar una prueba t.

El dashboard está pensado para una persona que no trabaja con datos. Por eso los filtros, los títulos de los gráficos y la sección de hallazgos están escritos sin términos estadísticos.

## Captura del dashboard

![Dashboard funcionando](captura_dashboard.png)

## Dashboard publicado

https://esperanza-vida-ronnie.streamlit.app

## Hallazgos principales

- La esperanza de vida promedio en todo el periodo es de 69,2 años.
- En los países desarrollados el promedio es de 79,2 años y en los países en desarrollo de 67,1 años.
- La diferencia de 12 años entre los dos grupos se confirmó con una prueba t (t = 29,77; p < 0,05).
- Los países con más años de escolaridad suelen tener mayor esperanza de vida (r = 0,75). Esto no prueba que una cosa cause la otra.
- Entre 2000 y 2015 el promedio mundial pasó de 66,8 a 71,6 años.

## Instalación y ejecución local

1. Clonar el repositorio:

```
git clone https://github.com/Rgonzalez474/esperanza-vida-dashboard.git
cd esperanza-vida-dashboard
```

2. Instalar las librerías:

```
pip install -r requirements.txt
```

3. Ejecutar la aplicación:

```
streamlit run app.py
```

4. Abrir en el navegador la dirección http://localhost:8501

## Archivos

- `app.py`: código del dashboard.
- `Life_Expectancy_Data.csv`: dataset.
- `requirements.txt`: librerías necesarias.

## Autor

Ronnie González Orejuela
Curso: Programación para el análisis de datos (203008069), grupo 28
Universidad Nacional Abierta y a Distancia (UNAD)
Diciembre de 2026
