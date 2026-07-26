"""Open-loop simulation for the mass-spring-damper system."""

import matplotlib.pyplot as plt

import massParam as P
from dataPlotter import dataPlotter
from massAnimation import massAnimation
from massDynamics import massDynamics
from signalGenerator import signalGenerator


def main():
    mass = massDynamics()
    reference = signalGenerator(amplitude=0.5, frequency=0.02)
    force = signalGenerator(amplitude=1.0, frequency=0.05)

    data_plot = dataPlotter()
    animation = massAnimation()

    t = P.t_start
    while t < P.t_end:
        t_next_plot = t + P.t_plot
        while t < t_next_plot:
            r = reference.square(t)
            u = force.square(t)
            mass.update(u)
            t += P.Ts

        animation.update(mass.state)
        data_plot.update(t, mass.state, u, r)
        plt.pause(0.001)

    print("Press a key to close")
    plt.waitforbuttonpress()
    plt.close()


if __name__ == "__main__":
    main()
