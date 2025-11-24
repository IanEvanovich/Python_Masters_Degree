import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv
from scipy.integrate import fixed_quad

def f(x):                              
    return np.exp(-x)*jv(0,10*x)                   # Bessel Function (4) - "exp(-cλ)J0(rλ)", λ = x , r = 10 and c = 1.

def f1(x):                              
    return x*np.exp(-x)*jv(0,10*x)                 # Bessel Function (6) - "λ*exp(-cλ)*J0(rλ)", λ = x , r = 10 and c = 1.

def f2(x):                              
    return x*np.exp(-x)*jv(1,10*x)                 # Bessel Function (8) - "λ*exp(-cλ)*J1(rλ)", λ = x , r = 10 and c = 1.

def f3(x):                              
    return np.exp(-x)*jv(1,10*x)                   # Bessel Function (10) - "exp(-cλ)*J1(rλ)", λ = x , r = 10 and c = 1.

x = np.linspace(0, 15, 10000)

J4 = np.exp(-x)*jv(0,10*x)                   # Bessel Function (4) - "exp(-cλ)*J0(rλ)", λ = x , r = 10 and c = 1.
J6 = x*np.exp(-x)*jv(0,10*x)                 # Bessel Function (6) - "λ*exp(-cλ)*J0(rλ)", λ = x , r = 10 and c = 1.
J8 = x*np.exp(-x)*jv(1,10*x)                 # Bessel Function (8) - "λ*exp(-cλ)*J1(rλ)", λ = x , r = 10 and c = 1.
J10 = np.exp(-x)*jv(1,10*x)                  # Bessel Function (10) - "exp(-cλ)*J1(rλ)", λ = x , r = 10 and c = 1.

# Plot Bessel functions.
plt.figure(1)
plt.plot(x, J4, label = 'Bessel Function "exp(-cλ)J0(rλ)" (4)')
plt.plot(x, J6, label = 'Bessel Function "λ*exp(-cλ)*J0(rλ)" (6)') 
plt.plot(x, J8, label = 'Bessel Function "λ*exp(-cλ)*J1(rλ)" (8)') 
plt.plot(x, J10, label = 'Bessel Function "exp(-cλ)*J1(rλ)" (10)')
plt.legend()
plt.title("Bessel's Functions")
plt.grid()
plt.show()               

# Separate plot of functions. 
plt.figure(2)
plt.subplot(4,1,1)
plt.plot(x, J4) 
plt.grid()
plt.subplot(4,1,2)
plt.plot(x, J6)
plt.grid() 
plt.subplot(4,1,3)
plt.plot(x, J8) 
plt.grid()
plt.subplot(4,1,4)
plt.plot(x, J10) 
plt.grid()
plt.show()

# Gaussian quadrature of the Bessel functions.
J_qgauss = fixed_quad(f, 0, 10, n = 200)
J1_qgauss = fixed_quad(f1, 0, 10, n = 200)
J2_qgauss = fixed_quad(f2, 0, 10, n = 200)
J3_qgauss = fixed_quad(f3, 0, 10, n = 200)
print('Valor da integral de "exp(-cλ)*J0(rλ)" é = ', J_qgauss)
print('Valor da integral de "λ*exp(-cλ)*J0(rλ)" é = ', J1_qgauss)
print('Valor da integral de "λ*exp(-cλ)*J1(rλ)" é = ', J2_qgauss)
print('Valor da integral de "exp(-cλ)*J1(rλ)" é = ', J3_qgauss)