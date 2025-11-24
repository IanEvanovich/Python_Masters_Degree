#Objetivo:
# Para calcular a média, mediana e o desvio padrão de uma entrada conjunto de dados
# Exercício 6-18 do Chapman
# Programador: Ian Evananovich Vogado                   Data: 21/07/2021

# Chamada do pacote statistics e uma mudança de nome para o pacote.
import statistics as st

# Entrada dos valores que serão inseridos.
valuelist = []
nvals = int(input("Digite o número de valores que serão inseridos: "))

# Criando o vetor com os valores.
for x in range (0, nvals):
    valuelist.append(int(input('digite um valor {x}: ')))

# Uso do pacote estatistics, que calcula diretamente média, mediana e desvio padrão.    
media = st.mean(valuelist)
mediana = st.median(valuelist)
desvio = st.stdev(valuelist)
order = sorted(valuelist)

print ('-='*58)
print ('O número de dados inseridos foi: ', nvals)
print ('Os valores inseridos em ordem crescente, são: ', order)
print ('Média aritmética: ', media)
print ('Mediana: ', mediana)
print ('Desvio padrão: ', desvio)
    