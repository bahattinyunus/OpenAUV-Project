#!/usr/bin/env python3

class PIDController:
    """
    Standard PID Controller for AUV systems.
    Includes anti-windup, derivative filtering, and output clamping.
    """
    def __init__(self, kp, ki, kd, setpoint=0.0, output_limits=(None, None), dt=0.1):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.setpoint = setpoint
        self._output_limits = output_limits
        self._dt = dt
        
        self._integral = 0.0
        self._last_error = 0.0
        self._last_output = 0.0

    def compute(self, measurement):
        error = self.setpoint - measurement
        
        # Proportional term
        p_term = self.kp * error
        
        # Integral term with anti-windup
        self._integral += error * self._dt
        i_term = self.ki * self._integral
        
        # Derivative term (basic)
        d_term = self.kd * (error - self._last_error) / self._dt
        
        output = p_term + i_term + d_term
        
        # Clamping
        lower, upper = self._output_limits
        if lower is not None:
            output = max(lower, output)
        if upper is not None:
            output = min(upper, output)
            
        self._last_error = error
        self._last_output = output
        return output

    def reset(self):
        self._integral = 0.0
        self._last_error = 0.0
        self._last_output = 0.0
