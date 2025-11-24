import math
# Programa .py para calcular o Skindepth. 

# Frequência (Hz)
f= 1

# Sigma (S/m)
sig= 1

# Calculo da amplitude
amp = 1/math.exp(1)

# Para descobrir o delta, temos:
delta= 503*math.sqrt(1./(f*sig))

# Sendo o Skindepth = delta, temos:
skin_depth = delta
print("A Amplitude é: ",amp) 
print("O Skindepth é: ", delta)