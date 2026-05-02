import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Ingresos a lo largo del tiempo")

df = pd.DataFrame(list(db["revenue_by_day"].find({}, {'_id': 0})))
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

fig = px.line(
    df,
    x='date',
    y='total_revenue',
    title='Ingresos por día',
    labels={'date': 'Fecha', 'total_revenue': 'Ingresos totales'}
)

st.plotly_chart(fig, use_container_width=True)