![Illustration: the Lorenz attractor](assets/banner.jpg)

# Lorenz attractor

**Course project in numerical methods, third year of the Bachelor in Physics.**
Mizaan Katchera and Djilani Tliba · CY Cergy Paris Université · October 2022
Teacher: Christophe Oguey

[Report (PDF)](report/report.pdf) · [Code](lorenz.py)

The Lorenz system is three simple equations whose solutions are chaotic. We integrate it with two methods and compare them.

## What it does

* Integrates the system with fourth-order Runge-Kutta (RK4) and with Euler, both written by hand.
* Plots the trajectories in 3D, and x, y and z over time for both methods.
* The report also looks at the effect of small changes in the starting point and of the parameter ρ.

![Left, the attractor. Right, RK4 and Euler give different trajectories from the same start](assets/lorenz.png)

## Run it

```bash
pip install matplotlib
python lorenz.py
```

Change `RHO`, `INIT_X`, `INIT_Y` and `INIT_Z` at the top of the file to explore other cases.

Translated from French in 2026. The work itself is unchanged, apart from one plotting call updated for recent versions of matplotlib.
