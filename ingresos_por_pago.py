import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Ingresos por método de pago")

df = pd.DataFrame(list(db["revenue_by_payment"].find({}, {'_id': 0})))
df = df.sort_values('total_revenue', ascending=False)

fig = px.bar(
    df,
    x='payment_method',
    y='total_revenue',
    title='Ingresos por método de pago',
    labels={'payment_method': 'Método de pago', 'total_revenue': 'Ingresos totales'},
    color='payment_method'
)

st.plotly_chart(fig, use_container_width=True)