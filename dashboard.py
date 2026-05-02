import streamlit as st
import plotly.express as px
import pandas as pd
from conexion import get_db

db = get_db()

st.set_page_config(page_title="Dashboard E-Commerce BigData", layout="wide")
st.title("Dashboard - Análisis de Órdenes E-Commerce")
st.markdown("---")

# Grafico: pedidos_por_tiempo
st.subheader("a) Pedidos a lo largo del tiempo")
df = pd.DataFrame(list(db["orders_by_day"].find({}, {'_id': 0})))
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')
fig = px.line(df, x='date', y='total_orders', title='Pedidos por día', labels={'date': 'Fecha', 'total_orders': 'Total de pedidos'})
st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Grafico: ingresos_por_tiempo
st.subheader("b) Ingresos a lo largo del tiempo")
df = pd.DataFrame(list(db["revenue_by_day"].find({}, {'_id': 0})))
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')
fig = px.line(df, x='date', y='total_revenue', title='Ingresos por día', labels={'date': 'Fecha', 'total_revenue': 'Ingresos totales'})
st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Grafico: pedidos_por_estado
st.subheader("c) Pedidos por estado")
df = pd.DataFrame(list(db["orders_by_status"].find({}, {'_id': 0})))
col1, col2 = st.columns(2)
with col1:
    fig = px.bar(df, x='status', y='total_orders', title='Pedidos por estado', labels={'status': 'Estado', 'total_orders': 'Total de pedidos'})
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.pie(df, names='status', values='total_orders', title='Distribución por estado')
    st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Grafico: ingresos_por_pago
st.subheader("d) Ingresos por método de pago")
df = pd.DataFrame(list(db["revenue_by_payment"].find({}, {'_id': 0})))
df = df.sort_values('total_revenue', ascending=False)
fig = px.bar(df, x='payment_method', y='total_revenue', title='Ingresos por método de pago', labels={'payment_method': 'Método de pago', 'total_revenue': 'Ingresos totales'}, color='payment_method')
st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Grafico: productos_mas_vendidos
st.subheader("e) Productos más vendidos")
df = pd.DataFrame(list(db["top_products"].find({}, {'_id': 0})))
df = df.sort_values('total_quantity', ascending=True)
fig = px.bar(df, x='total_quantity', y='product_name', orientation='h', title='Top 20 productos más vendidos', labels={'product_name': 'Producto', 'total_quantity': 'Cantidad vendida'}, color='total_quantity')
st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Grafico: pedidos_por_semana
st.subheader("f) Pedidos por día de la semana")
df = pd.DataFrame(list(db["orders_by_weekday"].find({}, {'_id': 0})))
df = df.sort_values('weekday_num')
fig = px.bar(df, x='weekday', y='total_orders', title='Pedidos por día de la semana', labels={'weekday': 'Día', 'total_orders': 'Total de pedidos'}, color='total_orders')
st.plotly_chart(fig, use_container_width=True)
st.markdown("---")

# Grafico: ingresos_por_moneda
st.subheader("g) Ingresos por moneda")
df = pd.DataFrame(list(db["revenue_by_currency"].find({}, {'_id': 0})))
df = df.sort_values('total_revenue', ascending=False)
col1, col2 = st.columns(2)
with col1:
    fig = px.bar(df, x='currency', y='total_revenue', title='Ingresos por moneda', labels={'currency': 'Moneda', 'total_revenue': 'Ingresos totales'}, color='currency')
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.pie(df, names='currency', values='total_revenue', title='Distribución de ingresos por moneda')
    st.plotly_chart(fig, use_container_width=True)