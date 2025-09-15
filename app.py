import streamlit as st
import pandas as pd

st.title('teclados gamers')
df = pd.read_csv('D:\\webscraping\\dataimport_scraper\\teclados_gamers.csv', sep=';')
st.write('tabla de datos extraidas: ')
st.dataframe(df)

st.write('grafico de precios')
st.bar_chart(df.set_index('nombre')['precio'])
#para correr es: streamlit run app.py
