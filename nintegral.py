# Programa com objetivo de calcular as integrais numéricas para qualquer i, da função "Φ(x,i) = x^i*(1-x)".
# Utilizando a regra dos trapézios, regra de simpson e a quadratura gaussiana como rotinas.

def f(x):                              # Função Φ(x,i) = x^i*(1-x) para qualquer i.    
    return x**i*(1-x)

from nintroutines import trapez,simpson
import scipy as sp
from scipy.integrate import fixed_quad

i = int(input("Digite um valor (i) para Função Φ(x,i) = x^i*(1-x) =  "))

a,b = 0,1                              # Limites de integração inferior(a) e superior(b).
n = 200                                # Número de subintervalos.

r = trapez(f, a, b, n)
s = simpson(f, a, b, n)
g = fixed_quad(f, a, b, n = 200)

# Resultado da Integral: "Φ(x,i) = x^i*(1-x)" = 1/12 = 0.08333
print('Sendo o número de subintervalos = ', n)
print('A integral da função "Φ(x,i)" pela regra dos Trapézios tem valor = ', r) 
print('A integral da função "Φ(x,i)" pela regra de Simpson tem valor = ', s) 
print('A integral da função "Φ(x,i)" pela quadratura Gaussiana = ', g) 
