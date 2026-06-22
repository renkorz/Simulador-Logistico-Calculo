# E*s+pecificación de Proyecto: Simulador de Optimización de Combustible (Logística)
**Instrucciones para el Agente (Google Antigravity):** Eres un ingeniero de software autónomo y debes desarrollar este proyecto basándote en las siguientes especificaciones matemáticas y técnicas. El objetivo final es la entrega de un proyecto académico con calificación máxima para la carrera de Ingeniería en Informática / Analista Programador.

## 1. Contexto y Objetivos
El proyecto consiste en desarrollar un **Simulador Logístico de Consumo de Combustible** para transporte vehicular terrestre. 
El software debe permitir a los usuarios (incluso aquellos sin conocimientos técnicos o matemáticos) visualizar y calcular la velocidad óptima a la que debe viajar un vehículo para minimizar su consumo de combustible, utilizando Cálculo Diferencial (Derivadas).

## 2. Modelo Matemático a Implementar
El núcleo del simulador se basa en la optimización de una función cuadrática de consumo.

* **Función de Consumo:** `C(v) = a * v^2 - b * v + c`
    * `C(v)`: Consumo de combustible (ej. L/100km).
    * `v`: Velocidad (km/h).
    * `a`: Coeficiente de resistencia aerodinámica.
    * `b`: Coeficiente de eficiencia del motor.
    * `c`: Consumo base en ralentí.
* **Optimización (La Derivada):** Para encontrar el consumo mínimo, el sistema debe calcular la primera derivada de la función respecto a la velocidad (`v`), igualarla a cero y despejar `v`.
    * `C'(v) = 2a * v - b = 0`
    * **Velocidad Óptima:** `v = b / (2a)`

## 3. Requerimientos de Software y Stack Tecnológico
El agente de Antigravity debe configurar un entorno de desarrollo que incluya:
1.  **Backend / Lógica:** Python (recomendado por su facilidad para el cálculo matemático). Uso de librerías como `numpy` o `sympy` si se requiere validación simbólica, aunque el cálculo es directo.
2.  **Frontend / Interfaz Visual:** Se requiere una interfaz interactiva. Se sugiere encarecidamente utilizar **Streamlit** o **Gradio** por su rapidez de implementación y excelente visualización de gráficos.
3.  **Visualización de Datos:** Integrar `matplotlib` o `plotly` para graficar la parábola de la función `C(v)` y marcar claramente el punto mínimo (el vértice) donde la derivada es cero.

## 4. Funcionalidades Clave (User Stories)
* [ ] **Controles Interactivos:** El usuario debe poder ajustar los parámetros `a`, `b` y `c` mediante *sliders* o campos de entrada numérica.
* [ ] **Cálculo en Tiempo Real:** Al mover los controles, el sistema debe recalcular instantáneamente la velocidad óptima `v` y el consumo mínimo esperado.
* [ ] **Gráfico Dinámico:** El gráfico debe actualizarse en tiempo real, mostrando la curva y un marcador (ej. un punto rojo) en la coordenada `(v_optima, C_minimo)`.
* [ ] **Sección Educativa ("El Elevator Pitch"):** La interfaz debe incluir un panel de texto explicativo que traduzca la matemática a lenguaje de negocios, utilizando la analogía del "valle y el sensor de inclinación (derivada)".

## 5. Plan de Tareas para Antigravity (Implementation Plan)
Por favor, ejecuta el siguiente plan paso a paso:
1.  **Paso 1: Inicialización.** Crea el entorno virtual e instala las dependencias (`streamlit`, `matplotlib`, `numpy`).
2.  **Paso 2: Lógica Matemática.** Crea un módulo `model.py` con las funciones puras para calcular `C(v)` y la derivada `C'(v)`.
3.  **Paso 3: Interfaz de Usuario.** Crea el archivo `app.py` configurando el layout de Streamlit, incluyendo una barra lateral para los controles y una sección principal para el gráfico.
4.  **Paso 4: Integración y Visualización.** Conecta los inputs del usuario con el modelo matemático y renderiza el gráfico usando Plotly o Matplotlib dentro de Streamlit.
5.  **Paso 5: Pruebas Automáticas.** El subagente de navegador debe abrir la aplicación Streamlit en el puerto local y verificar que los controles modifican correctamente la gráfica.
6.  **Paso 6: Documentación.** Genera un `README.md` exhaustivo explicando cómo ejecutar el proyecto y el marco teórico matemático para la presentación final.

## 6. Criterios de Calidad
* El código debe estar altamente comentado y tipado (Type Hints en Python).
* La UI debe verse profesional, limpia y orientada a una presentación de nivel universitario.
* El artefacto final debe estar listo para ser ejecutado con un simple comando (ej. `streamlit run app.py`).
