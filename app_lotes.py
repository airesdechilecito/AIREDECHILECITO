import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="Masterplan Chilecito - Inversión", layout="wide")

st.title("🏗️ Masterplan Chilecito: Oportunidad de Desarrollo")
st.write("---")

# Introducción estratégica
st.markdown("""
### Visión de Negocio: Adquisición de Tierra Bruta
Esta propuesta está diseñada para inversores que buscan capturar la **plusvalía del desarrollo**. 
Al ingresar en una etapa previa a la infraestructura, el costo de entrada se reduce drásticamente, permitiendo que el margen de urbanización quede en manos del desarrollador.
""")

# Panel lateral de variables financieras
st.sidebar.header("📊 Parámetros del Proyecto")
sup_total_ha = 32
cant_lotes = 600
m2_promedio_lote = 500

valor_tierra_usd = st.sidebar.number_input("Valor de Adquisición (USD)", value=120000, step=5000)
costo_obra_estimado = st.sidebar.number_input("Inversión Infraestructura (USD)", value=80000, step=5000)
precio_venta_lote_final = st.sidebar.number_input("Precio Venta Lote Terminado (USD)", value=1800, step=100)

# Cálculos Técnicos
inversion_total = valor_tierra_usd + costo_obra_estimado
ingreso_proyectado = cant_lotes * precio_venta_lote_final
utilidad_neta = ingreso_proyectado - inversion_total
roi_proyecto = (utilidad_neta / inversion_total) * 100
costo_por_m2_obra = costo_obra_estimado / (sup_total_ha * 10000)

# Mostrar Métricas Principales
col1, col2, col3, col4 = st.columns(4)
col1.metric("Inversión Total", f"USD {inversion_total:,.0f}")
col2.metric("Ingreso por Ventas", f"USD {ingreso_proyectado:,.0f}")
col3.metric("Utilidad Neta", f"USD {utilidad_neta:,.0f}")
col4.metric("ROI Estimado", f"{roi_proyecto:.1f}%")

st.write("---")

# Sección de Desglose Técnico
st.subheader("🛠️ Análisis de Infraestructura y Costos")

# Tabla de costos por m2
datos_infra = {
    "Concepto": ["Apertura de Calles", "Red Eléctrica", "Red de Agua", "Trámites y Mensura", "Contingencias"],
    "Distribución %": [20, 35, 25, 10, 10],
    "Costo Est. (USD)": [costo_obra_estimado * 0.20, costo_obra_estimado * 0.35, 
                         costo_obra_estimado * 0.25, costo_obra_estimado * 0.10, 
                         costo_obra_estimado * 0.10]
}
df_costos = pd.DataFrame(datos_infra)

col_a, col_b = st.columns([2, 1])

with col_a:
    st.dataframe(df_costos, use_container_width=True)

with col_b:
    st.info(f"""
    **Indicadores por m²:**
    * Costo de obra: **USD {costo_por_m2_obra:.4f} / m²**
    * Costo de adquisición: **USD {valor_tierra_usd / (sup_total_ha * 10000):.4f} / m²**
    """)

st.warning("⚠️ La ausencia de servicios actuales es la garantía de la plusvalía futura para el desarrollador.")