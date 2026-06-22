import numpy as np
from typing import Tuple, List

def calculate_consumption(v: np.ndarray, a: float, b: float, c: float) -> np.ndarray:
    """
    Calcula el consumo de combustible C(v) = a * v^2 - b * v + c.
    
    Args:
        v: Arreglo de velocidades (numpy array).
        a: Coeficiente de resistencia aerodinámica.
        b: Coeficiente de eficiencia del motor.
        c: Consumo base en ralentí.
        
    Returns:
        Arreglo con el consumo calculado para cada velocidad.
    """
    return a * (v**2) - b * v + c

def calculate_derivative(v: np.ndarray, a: float, b: float) -> np.ndarray:
    """
    Calcula la derivada del consumo C'(v) = 2a * v - b.
    
    Args:
        v: Arreglo de velocidades (numpy array).
        a: Coeficiente de resistencia aerodinámica.
        b: Coeficiente de eficiencia del motor.
        
    Returns:
        Arreglo con la derivada calculada para cada velocidad.
    """
    return 2 * a * v - b

def find_optimal_velocity(a: float, b: float) -> float:
    """
    Encuentra la velocidad óptima donde la derivada es cero (v = b / (2a)).
    Si a es 0, no hay un mínimo parabólico, se retorna 0 para evitar división por cero.
    
    Args:
        a: Coeficiente de resistencia aerodinámica.
        b: Coeficiente de eficiencia del motor.
        
    Returns:
        Velocidad óptima.
    """
    if a == 0:
        return 0.0
    return b / (2 * a)
