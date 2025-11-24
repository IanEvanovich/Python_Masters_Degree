#Objetivo:
# Uma bola arremessada em um angulo theta em uma velocidade específica em um ponto da superfície da terra. 
# Ignorando atrito e curvatura da terra.
#
# Programador: Ian Evananovich Vogado                   Data: 20/05/2021

import math

# Constantes
DEGREES_2_RAD = 0.01745329
GRAVIDADE = -9.81

# Variáveis: 
max_range = 0
max_degrees = 0
v0 = 20

for theta in range(0, 90) :
    print(theta)        
    radiano = theta * DEGREES_2_RAD
    range_0 = (-2. * v0**2 / GRAVIDADE) * math.sin(radiano) * math.cos(radiano)

    print ('Theta = ', theta, ' degrees; range = ', range_0,'degrees')
 
if (range_0) > max_range: 
    max_range = range_0
    max_degrees = theta

print ('Max range = ', max_range, 'and ', max_degrees, 'degrees')