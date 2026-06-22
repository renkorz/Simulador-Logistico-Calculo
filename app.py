import streamlit as st
import numpy as np
import plotly.graph_objects as go
from model import calculate_consumption, calculate_derivative, find_optimal_velocity

# Configuración de la página
st.set_page_config(
    page_title="Simulador de Optimización de Combustible",
    page_icon="🚛",
    layout="wide"
)

# Título y encabezado
st.title("Simulador Logístico de Consumo de Combustible 🚛")
st.markdown("""
Esta herramienta utiliza Cálculo Diferencial para encontrar la velocidad óptima a la que debe viajar un vehículo para minimizar su consumo de combustible.
""")

# Barra lateral para controles amigables
st.sidebar.header("Características del Vehículo")
st.sidebar.markdown("Calcularemos los coeficientes matemáticos basados en variables reales para obtener consumos lógicos.")

# 1. Carrocería (Afecta 'a': Resistencia aerodinámica)
tipo_carroceria = st.sidebar.selectbox(
    "Tipo de Carrocería",
    options=["Sedán (Aerodinámico)", "SUV (Familiar)", "Furgoneta / Pick-up"],
    index=0
)
mapa_a = {
    "Sedán (Aerodinámico)": 0.001,
    "SUV (Familiar)": 0.0015,
    "Furgoneta / Pick-up": 0.002
}
a = mapa_a[tipo_carroceria]

# 2. Motorización (Afecta la velocidad óptima y el consumo base)
motor = st.sidebar.selectbox(
    "Motorización (Cilindrada)",
    options=["1.2 L (Económico)", "1.6 L (Estándar)", "1.8 L (Potencia Media)", "2.0 L (Alto Desempeño)"],
    index=1
)
mapa_motor = {
    "1.2 L (Económico)": {"v_opt_base": 80, "c_min_base": 5.0},
    "1.6 L (Estándar)": {"v_opt_base": 90, "c_min_base": 6.0},
    "1.8 L (Potencia Media)": {"v_opt_base": 100, "c_min_base": 7.0},
    "2.0 L (Alto Desempeño)": {"v_opt_base": 110, "c_min_base": 8.0}
}
v_opt_objetivo = mapa_motor[motor]["v_opt_base"]
c_min_objetivo = mapa_motor[motor]["c_min_base"]

# 3. Nivel de Carga (Aumenta el consumo mínimo)
nivel_carga = st.sidebar.select_slider(
    "Nivel de Carga",
    options=["Vacío", "Media Carga", "Completamente Lleno"],
    value="Media Carga"
)
mapa_carga = {
    "Vacío": 0.0,
    "Media Carga": 1.5,
    "Completamente Lleno": 3.0
}
c_min_objetivo += mapa_carga[nivel_carga]

# --- REVERSER ENGINEERING DE LOS COEFICIENTES ---
# Sabemos que v_opt = b / (2a)  =>  b = 2 * a * v_opt
b = 2 * a * v_opt_objetivo

# Sabemos que c_min = c - a * v_opt^2  =>  c = c_min + a * v_opt^2
c = c_min_objetivo + a * (v_opt_objetivo ** 2)

st.sidebar.markdown("---")
st.sidebar.markdown("### Coeficientes Generados:")
st.sidebar.info(f"**a** = {a:.4f}\n\n**b** = {b:.4f}\n\n**c** = {c:.4f}")

# Configuración del Gráfico
st.sidebar.markdown("---")
st.sidebar.header("Vista del Gráfico")
zoom_max = st.sidebar.slider(
    "Zoom de Velocidad Máxima (km/h)",
    min_value=50, max_value=250, value=150, step=10
)

# Cálculos
v_opt = find_optimal_velocity(a, b)
c_min = calculate_consumption(np.array([v_opt]), a, b, c)[0]

# Crear un rango de velocidades para la gráfica según el zoom
v_rango = np.linspace(0, zoom_max, 200)
consumo_rango = calculate_consumption(v_rango, a, b, c)

# Layout principal en dos columnas
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Curva de Consumo vs Velocidad")
    
    # Crear gráfico interactivo con Plotly
    fig = go.Figure()
    
    # Añadir la curva de consumo con relleno
    fig.add_trace(go.Scatter(
        x=v_rango, 
        y=consumo_rango,
        mode='lines',
        name='Consumo C(v)',
        line=dict(color='#2980B9', width=4),
        fill='tozeroy',
        fillcolor='rgba(41, 128, 185, 0.1)'
    ))
    
    # Añadir el punto óptimo y detalles
    if 0 <= v_opt <= zoom_max:
        # Dibujar la línea tangente horizontal en el punto óptimo (Derivada = 0)
        v_tangent_start = max(0, v_opt - 20)
        v_tangent_end = min(zoom_max, v_opt + 20)
        fig.add_trace(go.Scatter(
            x=[v_tangent_start, v_tangent_end],
            y=[c_min, c_min],
            mode='lines',
            name='Derivada = 0 (Tangente)',
            line=dict(color='#27AE60', width=2, dash='solid')
        ))

        # Punto marcador del óptimo
        km_por_litro = 100 / c_min if c_min > 0 else 0
        fig.add_trace(go.Scatter(
            x=[v_opt],
            y=[c_min],
            mode='markers+text',
            name='Velocidad Óptima',
            marker=dict(color='#E74C3C', size=14, symbol='circle', line=dict(color='white', width=2)),
            text=[f'<b>Óptimo: {v_opt:.1f} km/h</b><br>{c_min:.1f} L/100km<br>({km_por_litro:.1f} km/L)'],
            textposition="top center",
        ))
        
        # Líneas guía (punteadas)
        fig.add_hline(y=c_min, line_dash="dash", line_color="gray", opacity=0.5)
        fig.add_vline(x=v_opt, line_dash="dash", line_color="gray", opacity=0.5)

    fig.update_layout(
        xaxis_title="Velocidad (km/h)",
        yaxis_title="Consumo de Combustible (L/100km)",
        hovermode="x unified",
        xaxis=dict(range=[0, zoom_max]),
        showlegend=True,
        legend=dict(yanchor="top", y=0.99, xanchor="left", x=0.01, bgcolor="rgba(0,0,0,0)"),
        margin=dict(l=20, r=20, t=30, b=20)
    )
    
    st.plotly_chart(fig, use_container_width=True, theme="streamlit")

with col2:
    st.subheader("Resultados del Cálculo")
    
    km_por_litro = 100 / c_min if c_min > 0 else 0
    
    st.metric(label="Velocidad Óptima (v)", value=f"{v_opt:.1f} km/h")
    st.metric(label="Consumo Mínimo Estimado", value=f"{c_min:.1f} L/100km")
    st.metric(label="Rendimiento Equivalente", value=f"{km_por_litro:.1f} km/L")
    
    st.markdown("---")
    
    # Sección Educativa
    st.subheader("💡 El Elevator Pitch Matemático")
    st.markdown("""
    **¿Cómo sabemos que este es el mínimo?**
    
    Imagina que la curva de consumo es un **valle**. Nuestro objetivo es encontrar el punto más bajo (el fondo del valle) para gastar la menor cantidad de combustible posible.
    
    El **Cálculo Diferencial** actúa como un **sensor de inclinación** (la derivada). 
    * Si la inclinación va hacia abajo, aún no llegamos al fondo.
    * Si la inclinación va hacia arriba, ya nos pasamos.
    
    En el fondo exacto del valle, la línea verde que ves en el gráfico es perfectamente plana. Es decir, **su inclinación (derivada) es cero**.
    
    $$C'(v) = 2a \cdot v - b = 0$$
    
    Despejando $v$, obtenemos la "fórmula mágica":
    
    $$v_{opt} = \\frac{b}{2a}$$
    """)
