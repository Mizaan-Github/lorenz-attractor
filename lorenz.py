# Imports

import math as m 
import matplotlib.pyplot as plt

# Initial conditions and parameters.

SIGMA = 10
BETA = 8/3
RHO = 28
DURATION = 50
STEP = 0.01  
INIT_X = 0
INIT_Y = 0.01
INIT_Z = 0


N_STEPS = m.floor(DURATION / STEP)

# Lorenz equation

def lorenz(x:float,y:float,z:float):
    return SIGMA * (y - x), x * (RHO - z) - y, x * y - BETA * z
    
# Runge-Kutta 4

def last_step_rk4(v:float,k1:float,k2:float,k3: float,k4: float):
    return v + (k1 + 2 * k2 + 2 * k3 + k4) * (STEP / 6)
    
def runge_kutta_4(x: float, y: float, z: float):
    # for _ in range(0, N_STEPS):
    "RK4 formula to find the next point"
    k1x,k1y,k1z = lorenz(x, y, z)
    
    P_2 = STEP / 2
    
    k2x,k2y,k2z = lorenz(x + k1x * P_2, y + k1y * P_2, z + k1z * P_2)
    
    k3x,k3y,k3z = lorenz(x + k2x * P_2, y + k2y * P_2, z + k2z * P_2)
    
    k4x,k4y,k4z = lorenz(x + STEP * k3x, y + STEP * k3y, z + STEP * k3z)
    
    x1 = last_step_rk4(x, k1x, k2x, k3x, k4x)
    y1 = last_step_rk4(y, k1y, k2y, k3y, k4y)
    z1 = last_step_rk4(z, k1z, k2z, k3z, k4z)
    
    return x1,y1,z1
        
def lorenz_rk4():
    x,y,z = [INIT_X], [INIT_Y], [INIT_Z]
    for i in range(0, N_STEPS):
        xi_1,yi_1,zi_1 = runge_kutta_4(x[i], y[i], z[i])
        x.append(xi_1)
        y.append(yi_1)
        z.append(zi_1)
    return x,y,z

# Euler

def lorenz_euler():
    x, y, z = [INIT_X], [INIT_Y], [INIT_Z]
    for i in range(0, N_STEPS):
        xi_1, yi_1, zi_1 = lorenz(x[i], y[i], z[i])
        x.append(x[i] + xi_1 * STEP)
        y.append(y[i] + yi_1 * STEP)
        z.append(z[i] + zi_1 * STEP)
    return x,y,z

# Plots

def plot_rk4_euler(rk4:tuple,euler:tuple):
    x_rk4,y_rk4,z_rk4 = rk4
    x_euler,y_euler,z_euler = euler
    
    fig = plt.figure()
    
    ax = fig.add_subplot(projection='3d')
    
    ax.plot(x_rk4, y_rk4, z_rk4, 'r', linewidth = 0.5) # RK4
    ax.plot(x_euler, y_euler, z_euler, 'b', linewidth = 0.5) # Euler
    
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_zlabel('z')
    plt.legend(["RK4","Euler"])
    
    plt.title('Lorenz attractor: x0 = ' + str(INIT_X) + ', y0 = ' + str(INIT_Y) + ', z0 = ' + str(INIT_Z))
    
    plt.draw()
    plt.show()
    
# Display

def plot_axis_differences(rk4: tuple, euler: tuple):
    x_rk4, y_rk4, z_rk4 = rk4
    x_euler,y_euler,z_euler = euler
    
    fig, axs = plt.subplots(3)
    
    fig.suptitle('Gaps per axis, RK4 vs Euler')
    
    range_steps =  range(N_STEPS + 1)
    
    axs[0].plot(range_steps,x_rk4, 'r', linewidth=0.5)
    axs[0].plot(range_steps,x_euler, 'b', linewidth=0.5)
    axs[1].plot(range_steps,y_rk4, 'r', linewidth=0.5)
    axs[1].plot(range_steps,y_euler, 'b', linewidth=0.5)
    axs[2].plot(range_steps,z_rk4, 'r', linewidth=0.5)
    axs[2].plot(range_steps,z_euler, 'b', linewidth=0.5)
    
    axs[0].legend(["x rk4","x euler"])
    axs[1].legend(["y rk4","y euler"])
    axs[2].legend(["z rk4","z euler"])
    
    plt.draw()
    plt.show()

def plot_all(rk4:tuple,euler:tuple):
    plot_rk4_euler(rk4, euler)
    plot_axis_differences(rk4, euler)
    
# Display (two plots)

rk4 = lorenz_rk4()

euler = lorenz_euler()

plot_all(rk4, euler)