import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Pedidos a lo largo del tiempo")

df = pd.DataFrame(list(db["orders_by_day"].find({}, {'_id': 0})))
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

fig = px.line(
    df,
    x='date',
    y='total_orders',
    title='Pedidos por día',
    labels={'date': 'Fecha', 'total_orders': 'Total de pedidos'}
)

st.plotly_chart(fig, use_container_width=True)