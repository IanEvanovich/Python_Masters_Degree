import cmath
import math
# Resultado da imaginária de Ex = (1.8022455603198667e-06+2.8068311573671627e-06j)

phi = cmath.atan(2.8068311573671627e-06j/1.8022455603198667e-06j)
phi_rad = phi*(180/math.pi)
print("Resultado de phi", phi)
print("Em radianos:", phi_rad)

# Valor de Fase apresenta comportamento estranho por ser maior que 45°.