from filt1 import list_J1140 #QUANDO TROCAR O NOME DA LISTA TROCA EM TODOS OS LOCAIS
import numpy as np
import matplotlib.pyplot as plt

c=1
s=-7.91001919e0
a=8.79671439570e-2
r1= np.arange(0.01,10000,500)

lista2=[]
n= len(list_J1140) +1 #esse n vai servir como o final do laço, n+1 é pq o python começa a contar do zero.
for i in range(1,n): #condição de repetição for para gera n+1 funções de klamda
    lambn= (1/r1)*10**(s+(i-1)*a) #funções de acordo com artigo
    klamb=np.exp(-c*lambn) #funções de  acordo com o artigo
    lista2.append(klamb) # a função append é para retornar o valor do laço em forma de lista, neste caso a lista 2.

result = np.dot(list_J1140,lista2)/r1 # a funçãi np.dot(vetor1,vetor2) faz o produto escalar dos vetores 1 e 2

#   IMPORTANTE!!!

import filtros_analiticos as fa
filt=fa.Filtros(r1,c)
x1=filt.filtro10(r1,c) #AQUI FAZ OS TESTES DOS FILTROS

erros=(np.abs(x1-result)/x1)*100

plt.plot(erros,'.')
plt.xscale('log')
plt.yscale('log')
plt.show()


