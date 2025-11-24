import math
import cmath
# Programa para achar a parte real e imaginária de Ex e Hy.
# m = 1
# mi = Permissividade
# e = Permeabilidade
# sendo o numero de onda

mi = 4*math.pi*10**-7
e = 8.8541*10**-12
w = 10

k = w*math.sqrt(mi*e)
z = 100

Ex = cmath.exp(1)**1j*k*z
Hy = -k*cmath.exp(1)**1j*k*z/mi*w

print("Ex: ",Ex)
print("Hy: ", Hy)