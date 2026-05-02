import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Pedidos por día de la semana")

df = pd.DataFrame(list(db["orders_by_weekday"].find({}, {'_id': 0})))
df = df.sort_values('weekday_num')

fig = px.bar(
    df,
    x='weekday',
    y='total_orders',
    title='Pedidos por día de la semana',
    labels={'weekday': 'Día', 'total_orders': 'Total de pedidos'},
    color='total_orders'
)

st.plotly_chart(fig, use_container_width=True)