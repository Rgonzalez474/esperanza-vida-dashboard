import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

st.set_page_config(page_title='Esperanza de vida en el mundo', layout='wide')
sns.set_style('whitegrid')

st.title('Esperanza de vida en el mundo (2000-2015)')
st.write('Dashboard del análisis exploratorio hecho en la Tarea 3 con el dataset '
         'Life Expectancy de la Organización Mundial de la Salud (OMS).')


# Carga de datos (con cache para que no lea el CSV cada vez que se mueve un filtro)
@st.cache_data
def cargar_datos():
    df = pd.read_csv('Life_Expectancy_Data.csv')
    df.columns = df.columns.str.strip()
    df = df.rename(columns={'Country': 'País', 'Year': 'Año', 'Status': 'Grupo',
                            'Life expectancy': 'Esperanza de vida',
                            'Schooling': 'Años de escolaridad',
                            'Adult Mortality': 'Mortalidad adulta',
                            'GDP': 'PIB per cápita'})
    df['Grupo'] = df['Grupo'].replace({'Developed': 'Desarrollado',
                                       'Developing': 'En desarrollo'})
    df = df.dropna(subset=['Esperanza de vida'])
    return df


df = cargar_datos()

# Sidebar - Filtros
with st.sidebar:
    st.header('Filtros')
    grupos = st.multiselect('Grupo de países:', sorted(df['Grupo'].unique()),
                            default=sorted(df['Grupo'].unique()))
    anios = st.slider('Rango de años:', int(df['Año'].min()), int(df['Año'].max()),
                      (int(df['Año'].min()), int(df['Año'].max())))
    st.caption('Los gráficos y los números de la página cambian según estos filtros.')

df_anios = df[(df['Año'] >= anios[0]) & (df['Año'] <= anios[1])]
df_filtrado = df_anios[df_anios['Grupo'].isin(grupos)]

if df_filtrado.empty:
    st.warning('No hay datos con los filtros elegidos. Seleccione al menos un grupo de países.')
    st.stop()

colores = {'Desarrollado': '#1f77b4', 'En desarrollo': '#ff7f0e'}

# ---------------- Exploración de datos ----------------
st.header('Exploración de datos')
col1, col2, col3 = st.columns(3)
col1.metric('Registros', len(df_filtrado))
col2.metric('Esperanza de vida promedio', f"{df_filtrado['Esperanza de vida'].mean():.1f} años")
col3.metric('Desviación estándar', f"{df_filtrado['Esperanza de vida'].std():.1f} años")

columnas = ['País', 'Año', 'Grupo', 'Esperanza de vida', 'Años de escolaridad',
            'Mortalidad adulta', 'PIB per cápita']
st.dataframe(df_filtrado[columnas], width='stretch', height=250)

# ---------------- Visualizaciones ----------------
st.header('Visualizaciones')
g1, g2, g3 = st.columns(3)

with g1:
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.boxplot(data=df_filtrado, x='Grupo', y='Esperanza de vida', hue='Grupo',
                palette=colores, legend=False, ax=ax)
    ax.set_title('Esperanza de vida por grupo de países')
    ax.set_xlabel('')
    ax.set_ylabel('Esperanza de vida (años)')
    st.pyplot(fig)
    plt.close(fig)

with g2:
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.regplot(data=df_filtrado, x='Años de escolaridad', y='Esperanza de vida',
                scatter_kws={'alpha': 0.4, 's': 15}, line_kws={'color': 'red'}, ax=ax)
    ax.set_title('Escolaridad y esperanza de vida')
    ax.set_xlabel('Años de escolaridad')
    ax.set_ylabel('Esperanza de vida (años)')
    st.pyplot(fig)
    plt.close(fig)

with g3:
    fig, ax = plt.subplots(figsize=(5, 4))
    sns.lineplot(data=df_filtrado, x='Año', y='Esperanza de vida', hue='Grupo',
                 palette=colores, marker='o', errorbar=None, ax=ax)
    ax.set_title('Evolución de la esperanza de vida')
    ax.set_xlabel('Año')
    ax.set_ylabel('Esperanza de vida promedio (años)')
    ax.legend(title='')
    st.pyplot(fig)
    plt.close(fig)

# ---------------- Validación estadística ----------------
st.header('Validación estadística')
st.write('Se comparó la esperanza de vida de los países desarrollados con la de los países '
         'en desarrollo (prueba t de Student de la Tarea 3). La prueba usa los dos grupos, '
         'por eso solo cambia con el filtro de años.')

des = df_anios[df_anios['Grupo'] == 'Desarrollado']['Esperanza de vida']
dev = df_anios[df_anios['Grupo'] == 'En desarrollo']['Esperanza de vida']
t, p = stats.ttest_ind(des, dev)

v1, v2, v3 = st.columns(3)
v1.metric('Promedio países desarrollados', f'{des.mean():.1f} años')
v2.metric('Promedio países en desarrollo', f'{dev.mean():.1f} años')
v3.metric('Diferencia', f'{des.mean() - dev.mean():.1f} años')

if p < 0.05:
    st.success(f'En promedio, una persona de un país desarrollado vive {des.mean() - dev.mean():.1f} '
               'años más que una de un país en desarrollo. La prueba indica que una diferencia '
               'de este tamaño es muy difícil de explicar por casualidad: la brecha entre los '
               'dos grupos es real.')
else:
    st.info('Con los años seleccionados, la diferencia entre los dos grupos es pequeña y '
            'podría deberse a la casualidad.')

with st.expander('Ver el detalle técnico de la prueba'):
    st.write(f'Estadístico t = {t:.2f}, valor p = {p:.2e}, nivel de significancia 0,05.')

# ---------------- Hallazgos ----------------
st.header('Hallazgos')

st.subheader('¿Qué analicé?')
st.write('Se revisó una base de datos de la Organización Mundial de la Salud con información '
         'de 193 países entre los años 2000 y 2015. Cada fila corresponde a un país en un año '
         'y registra cuántos años se espera que viva una persona, junto con datos de salud, '
         'educación y economía de ese país.')

st.subheader('¿Qué encontré?')
st.write('En el periodo completo, la esperanza de vida promedio es de 69 años, pero el '
         'resultado cambia bastante según el tipo de país: en los desarrollados es de 79 años '
         'y en los que están en desarrollo es de 67, es decir, 12 años menos. También se '
         'observó que los países donde la población estudia más años suelen tener una vida '
         'más larga. Entre 2000 y 2015 el promedio mundial subió cerca de cinco años.')

h1, h2 = st.columns(2)
with h1:
    fig, ax = plt.subplots(figsize=(6, 4))
    prom = df_filtrado.groupby('Grupo')['Esperanza de vida'].mean()
    ax.bar(prom.index, prom.values, color=[colores[g] for g in prom.index])
    for i, valor in enumerate(prom.values):
        ax.text(i, valor + 1, f'{valor:.0f} años', ha='center')
    ax.set_ylim(0, 95)
    ax.set_title('¿Cuántos años vive en promedio una persona?')
    ax.set_ylabel('Años de vida')
    st.pyplot(fig)
    plt.close(fig)

with h2:
    fig, ax = plt.subplots(figsize=(6, 4))
    niveles = pd.cut(df_filtrado['Años de escolaridad'], bins=[0, 8, 12, 25],
                     labels=['Hasta 8 años', 'De 8 a 12 años', 'Más de 12 años'])
    por_nivel = df_filtrado.groupby(niveles, observed=True)['Esperanza de vida'].mean()
    ax.bar(por_nivel.index.astype(str), por_nivel.values, color='#2ca02c')
    for i, valor in enumerate(por_nivel.values):
        ax.text(i, valor + 1, f'{valor:.0f} años', ha='center')
    ax.set_ylim(0, 95)
    ax.set_title('¿Se vive más donde se estudia más?')
    ax.set_xlabel('Tiempo de estudio promedio de la población')
    ax.set_ylabel('Años de vida')
    st.pyplot(fig)
    plt.close(fig)

st.subheader('¿Qué significa?')
st.write('El lugar donde nace una persona pesa mucho en la cantidad de años que puede vivir. '
         'La distancia entre los dos grupos de países se ha reducido, pero sigue siendo amplia. '
         'La educación aparece acompañando a los mejores resultados: donde se estudia más '
         'tiempo, se vive más. Los datos no permiten afirmar que estudiar sea la causa, porque '
         'en esos mismos países también hay mejores ingresos y mejores servicios de salud.')

st.subheader('¿Qué se recomendaría?')
st.write('Dar prioridad a los países en desarrollo con menos años de escolaridad cuando se '
         'asignen recursos de salud y educación, porque allí está la mayor brecha. Hacer '
         'seguimiento cada año a la esperanza de vida de esos países para comprobar si la '
         'distancia se sigue cerrando. Antes de invertir solo en educación, revisar junto con '
         'ella los ingresos y el acceso a salud, ya que los tres factores van de la mano.')

st.caption('Fuente de los datos: Life Expectancy (WHO), Kaggle. '
           'Elaborado por Ronnie González Orejuela - UNAD, 2026.')
