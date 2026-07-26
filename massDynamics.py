"""Dynamics model for the mass-spring-damper system."""

import numpy as np

import massParam as P


class massDynamics:
    """Propagate the nonlinear state model with fourth-order Runge-Kutta."""

    def __init__(self, alpha=0.0):
        self.state = np.array([
            [P.z0],
            [P.zdot0],
        ])

        # Model bounded parameter uncertainty when alpha is nonzero.
        self.m = P.m * (1.0 + alpha * (2.0 * np.random.rand() - 1.0))
        self.k = P.k * (1.0 + alpha * (2.0 * np.random.rand() - 1.0))
        self.b = P.b * (1.0 + alpha * (2.0 * np.random.rand() - 1.0))
        self.Ts = P.Ts
        self.force_limit = P.F_max

    def update(self, force):
        """Apply a force for one sample and return the measured position."""
        force = saturate(force, self.force_limit)
        self.rk4_step(force)
        return self.h()

    def f(self, state, force):
        """Return xdot for x=[z, zdot] and input force."""
        z = state.item(0)
        zdot = state.item(1)
        zddot = (force - self.b * zdot - self.k * z) / self.m
        return np.array([[zdot], [zddot]])

    def h(self):
        """Return the measured output y=[z]."""
        return np.array([[self.state.item(0)]])

    def rk4_step(self, force):
        """Integrate the state over one sample using RK4."""
        f1 = self.f(self.state, force)
        f2 = self.f(self.state + self.Ts / 2.0 * f1, force)
        f3 = self.f(self.state + self.Ts / 2.0 * f2, force)
        f4 = self.f(self.state + self.Ts * f3, force)
        self.state += self.Ts / 6.0 * (f1 + 2.0 * f2 + 2.0 * f3 + f4)


def saturate(value, limit):
    """Limit a scalar input to +/- limit."""
    if abs(value) > limit:
        return limit * np.sign(value)
    return value
