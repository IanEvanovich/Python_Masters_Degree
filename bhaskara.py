# Programa que calcula as raízes do segundo grau, considerando as 3 formas possíveis de resultados.
#
# Programador: Ian Evananovich Vogado                   Data: 03/05/2021

print ("Calculando as raízes de uma equação do segundo grau")
a = float(input("Digite o coeficiente A = "))
b = float(input("Digite o coeficiente B = "))
c = float(input("Digite o coeficiente C = "))

# Descobrindo delta e a raíz de delta.
delta = b**2-4*a*c
print ("Delta = ", delta)
raizdelta = delta**0.5
print("Raiz de delta = ", raizdelta)

# Fórmula de Bhaskara com delta calculado.
x1 = (-b+raizdelta)/(2*a)
x2 = (-b-raizdelta)/(2*a)

# Explorando os 3 tipos de resultados possíveis atráves das condições IF-ELIF-ELSE.
if (delta) < 0 :
    print ("Esta equação possui raízes imaginárias, descritas por j em vez do i. As Raízes são = ", x1, "e", x2)
elif (delta) == 0 :
    print ("A raíz desta equação é X:", x1)
else :
    print("As raízes da equação são", x1, "e" , x2)
