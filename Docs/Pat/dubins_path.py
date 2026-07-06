import matplotlib.pyplot as plt
import numpy as np 

#variables
dt = 0.001
t_sim = 60.0
f_step = int(t_sim / dt)
t = np.arange(0.0, t_sim, dt)
V = 0.2             #0.2 m/s
u = np.pi / 6       #30 radians/s

x_0 = 0
y_0 = 0
theta_0 = 0

def dubins_path(V, u, x_0, y_0, theta_0, dt):
    x_next = x_0 + V * np.cos(theta_0) * dt
    y_next = y_0 + V * np.sin(theta_0) * dt
    theta_next = theta_0 + u * dt
    return x_next, y_next, theta_next

X = [0]
Y = [0]
Theta = [0]
X.append(x_0)
Y.append(y_0)
Theta.append(theta_0)

for t_index in range(1, f_step):
    print(t_index)
    print(type(t_index))
    print(X[t_index])
    

    x_next, y_next, theta_next = dubins_path(V, u, X[t_index], Y[t_index], Theta[t_index], dt)
    X.append(x_next)
    Y.append(y_next)
    Theta.append(theta_next)

fig, ax = plt.subplots()
ax.plot(X, Y)
fig.savefig("dubins_test.png")
plt.show()
