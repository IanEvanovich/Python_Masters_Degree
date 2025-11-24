import math
# O tempo de pico é:
# tempo = 0.01s
t = 0.01
# z = 400 m
z = 400
# mi = permissividade 
mi = 4*math.pi*10**-7
# condutividade = 4
sig = 4

tempo_pico = (mi*sig*z**2)/6

print("O tempo de pico é: ", tempo_pico)