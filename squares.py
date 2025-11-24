# Programa squares 6-2 do Chapman.
# Programador: Ian Evanovich Vogado

# Criação dos valores de 1 a 10. O comando list para mostrar os valores iniciais durante o print.
start_array = list(range(1, 11))

# Colocando os valores ao quadrado.
squares = [x*x for x in start_array]

# Resultados mostrados na tela.
print('Os números são = ', start_array,'E seus quadrados são = ', squares)