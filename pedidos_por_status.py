import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Pedidos por estado")

df = pd.DataFrame(list(db["orders_by_status"].find({}, {'_id': 0})))

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        df,
        x='status',
        y='total_orders',
        title='Pedidos por estado',
        labels={'status': 'Estado', 'total_orders': 'Total de pedidos'}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.pie(
        df,
        names='status',
        values='total_orders',
        title='Distribución por estado'
    )
    st.plotly_chart(fig, use_container_width=True)