import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Productos más vendidos")

df = pd.DataFrame(list(db["top_products"].find({}, {'_id': 0})))
df = df.sort_values('total_quantity', ascending=True)

fig = px.bar(
    df,
    x='total_quantity',
    y='product_name',
    orientation='h',
    title='Top productos más vendidos',
    labels={'product_name': 'Producto', 'total_quantity': 'Cantidad vendida'},
    color='total_quantity'
)

st.plotly_chart(fig, use_container_width=True)