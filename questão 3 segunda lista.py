import math
# A velocidade de pico é:
# tempo = 0.01s
t = 0.30
# mi = permeabilidade magnética
mi = 4*math.pi*10**-7
# condutividade = 4
sig = 1

vel_pico = 1/math.sqrt(2*mi*sig*t)

print("A velocidade de pico é: ", vel_pico)
