import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.title("Ingresos por moneda")

df = pd.DataFrame(list(db["revenue_by_currency"].find({}, {'_id': 0})))
df = df.sort_values('total_revenue', ascending=False)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        df,
        x='currency',
        y='total_revenue',
        title='Ingresos por moneda',
        labels={'currency': 'Moneda', 'total_revenue': 'Ingresos totales'},
        color='currency'
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.pie(
        df,
        names='currency',
        values='total_revenue',
        title='Distribución de ingresos por moneda'
    )
    st.plotly_chart(fig, use_container_width=True)