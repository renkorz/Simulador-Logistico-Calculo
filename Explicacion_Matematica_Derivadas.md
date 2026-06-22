# Explicación Matemática: Aplicación de Derivadas en la Optimización Logística

Este documento está diseñado para ayudarte a explicar y defender teóricamente el simulador durante tu presentación. Detalla cómo y por qué se utilizan las derivadas en el código para resolver un problema de negocios del mundo real.

---

## 1. El Problema de Negocio
En el transporte logístico, viajar muy lento consume mucho combustible por el tiempo que el motor pasa encendido (consumo base en ralentí). Por otro lado, viajar muy rápido dispara el consumo debido a la resistencia aerodinámica (el choque contra el viento).

Existe un "punto dulce" (una velocidad exacta) donde el consumo es el mínimo posible. Nuestro objetivo matemático es encontrar esa velocidad.

## 2. La Función de Consumo (La Parábola)
En el simulador, modelamos el consumo de combustible $C$ en función de la velocidad $v$ usando una ecuación cuadrática (una parábola en forma de "U" o valle):

$$C(v) = a \cdot v^2 - b \cdot v + c$$

**¿Qué significa cada letra?**
*   **$v$**: La variable independiente (Velocidad en km/h).
*   **$a$**: El coeficiente cuadrático. Representa la **resistencia aerodinámica**. Al estar multiplicada por $v^2$, demuestra que a altas velocidades, el viento es el principal enemigo del consumo.
*   **$b$**: El coeficiente lineal. Representa la **eficiencia del motor** aprovechando la inercia.
*   **$c$**: El término independiente. Representa el **consumo base** o ralentí (lo que gasta el vehículo por el simple hecho de estar encendido o por tener carga pesada).

## 3. ¿Qué es la Derivada y por qué la usamos?
En cálculo, **la derivada de una función nos da su "tasa de cambio" o la "pendiente" (inclinación)** en cualquier punto exacto. 

Imagina que estás caminando por el borde de la parábola (el valle). 
* Si vas bajando, la pendiente es negativa.
* Si vas subiendo, la pendiente es positiva.
* **Justo en el fondo del valle, el terreno es perfectamente plano. La pendiente es exactamente CERO.**

Dado que el fondo del valle es nuestro punto de menor consumo, usamos la derivada para encontrar en qué velocidad $v$ la pendiente vale 0.

## 4. El Cálculo Paso a Paso (Reglas de Derivación)
Para derivar nuestra función $C(v) = a \cdot v^2 - b \cdot v + c$, aplicamos las reglas básicas del cálculo diferencial:

1.  **Regla de la potencia** para $a \cdot v^2$: Bajamos el exponente (2) a multiplicar y le restamos 1 al exponente. Queda: **$2a \cdot v$**.
2.  **Derivada de una variable lineal** para $-b \cdot v$: La derivada de $v$ es 1. Queda: **$-b$**.
3.  **Derivada de una constante** para $c$: La derivada de un número fijo (que no depende de $v$) es siempre **0**.

Uniendo todo, obtenemos la función derivada:
$$C'(v) = 2a \cdot v - b$$

## 5. Optimizando: Igualar a Cero
Ahora que tenemos la "fórmula de la inclinación", le ordenamos al sistema que busque el momento exacto donde la inclinación es cero (el fondo del valle).

$$2a \cdot v - b = 0$$

Despejamos $v$ matemáticamente:
1. Pasamos $b$ sumando al otro lado: 
   $$2a \cdot v = b$$
2. Pasamos $2a$ dividiendo:
   $$v = \frac{b}{2a}$$

**¡Esa es nuestra "Fórmula Mágica" programada en el simulador!** El sistema no prueba velocidades al azar; calcula instantáneamente la velocidad perfecta ($v_{opt}$) dividiendo el coeficiente de eficiencia entre el doble de la resistencia aerodinámica.

## 6. El Toque Maestro: La "Ingeniería Inversa"
Para que los datos de la aplicación se vieran realistas en la interfaz, hicimos el proceso matemático al revés. 

En lugar de pedirle al usuario que adivine valores para $a, b, c$, le pedimos datos reales (Carrocería, Motor, Carga). Con esto, establecemos un consumo mínimo objetivo ($c_{min}$) y una velocidad óptima objetivo ($v_{opt}$).

Sabiendo que:
1. $v_{opt} = \frac{b}{2a}$
2. $c_{min} = c - a \cdot v_{opt}^2$

El programa despeja automáticamente $b$ y $c$:
*   $b = 2 \cdot a \cdot v_{opt}$
*   $c = c_{min} + a \cdot v_{opt}^2$

Esto demuestra un dominio total del cálculo no solo para resolver fórmulas de izquierda a derecha, sino de aplicarlas inversamente para programar simuladores lógicos.
