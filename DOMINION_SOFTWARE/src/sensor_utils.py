#!/usr/bin/env python3

class LowPassFilter:
    """
    Simple Exponential Moving Average (EMA) Low Pass Filter.
    formula: y[n] = alpha * x[n] + (1 - alpha) * y[n-1]
    """
    def __init__(self, alpha=0.5, initial_value=0.0):
        self.alpha = alpha
        self.current_value = initial_value

    def update(self, measurement):
        self.current_value = (self.alpha * measurement) + ((1 - self.alpha) * self.current_value)
        return self.current_value

def pascals_to_meters(pascals, density=997.0):
    """
    Convert fluid pressure (Pascals) to depth (meters).
    Formula: P = rho * g * h -> h = P / (rho * g)
    Note: Subtracts standard atmospheric pressure (101325 Pa).
    """
    g = 9.80665
    depth = (pascals - 101325.0) / (density * g)
    return max(0.0, depth)
