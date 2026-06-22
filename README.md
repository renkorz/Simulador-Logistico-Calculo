# Simulador de Optimización de Combustible (Logística)

Este es un proyecto académico de nivel universitario para visualizar y calcular la velocidad óptima a la que debe viajar un vehículo logístico para minimizar el consumo de combustible. Utiliza el **Cálculo Diferencial** (derivadas) para encontrar el punto mínimo de una función cuadrática de consumo.

## Marco Teórico

El núcleo matemático se basa en la función de consumo en función de la velocidad ($v$):
$$C(v) = a \cdot v^2 - b \cdot v + c$$

Donde:
- $a$: Resistencia aerodinámica.
- $b$: Eficiencia del motor.
- $c$: Consumo base en ralentí.

Para minimizar el consumo, aplicamos la primera derivada y la igualamos a cero:
$$C'(v) = 2a \cdot v - b = 0$$

Despejando $v$, obtenemos la velocidad óptima:
$$v_{optima} = \frac{b}{2a}$$

## Stack Tecnológico
- **Python 3**: Lógica de cálculo.
- **NumPy**: Manejo eficiente de arreglos numéricos.
- **Streamlit**: Framework ágil para la creación de la interfaz web interactiva.
- **Plotly**: Visualización de gráficos interactivos, dándole un acabado más profesional y dinámico en comparación con alternativas estáticas.

## Instrucciones de Ejecución

1. Clona el repositorio y ubícate en la carpeta del proyecto.
2. Crea y activa un entorno virtual:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # En Windows
   # source venv/bin/activate  # En macOS/Linux
   ```
3. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecuta la aplicación de Streamlit:
   ```bash
   streamlit run app.py
   ```
5. Abre tu navegador web en la dirección que arroje la consola (generalmente `http://localhost:8501`).
