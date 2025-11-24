import math
# Programa para calcular a atenuação

pi = 3.141592653589793
mi = 4*pi*10**-7
z = 100
e = 8.8541*10**-12
w = 10
sigma = 1
A = 1
beta = w*math.sqrt((mi*e/2)*(math.sqrt(1+sigma**2/e**2*w**2)-1))

Amp = A*2.7183**(-beta*z)

print('o valor da amplitude é')
print(Amp)
