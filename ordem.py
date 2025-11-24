# Um programa para ler um conjunto de dados do dispositivo de entrada  
# coloca-los em ordem ascendente.
# Exercício 6-15 do Chapman.
# Programador: Ian Evananovich Vogado                   Data: 22/07/2021

# Comando para a criação de uma lista.
list = []

# Número de valores que serão colocados no programa.
nvals = int(input("Digite o número de valores que serão inseridos: "))

# Contador utilizado com o valor dado acima para a criação de um Loop.
for c in range(0,nvals):
    n = int(input('Digite um valor: '))
    if c == 0 or n > list[-1]:
        list.append(n)
    else:
        pos = 0
        while pos < len(list):
            if n <= list[pos]:
                list.insert(pos,n)
                break
            pos += 1

# Para visualizar os dados feitos pelo programa.
print ('-='*90)
print (f'Os valores digitados em ordem ascendente, são: {list}')
