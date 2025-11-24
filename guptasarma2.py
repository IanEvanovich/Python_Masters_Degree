from filtint_routine import gs_pes_J1140, del_J1140, s1_J1140, s1_J147, del_J147, gs_pes_J147
import filtint_routine as fr
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import fixed_quad
from scipy.special import jv
import math as mt

c = 1
r = np.logspace(-2,4, num = 50)
# Filtro J0/J1. 61 ou 47 pontos (Guptasarma e Singh, 1997) chamado pela rotina. =======================================
kgs_abs=[]
n= len(gs_pes_J147) 
for i in range(1,n+1): 
    lambn= (1/r)*10**(s1_J147+(i-1)*del_J147)
    klamb=np.exp(-c*lambn) 
    kgs_abs.append(klamb) 

f = np.dot(gs_pes_J147,kgs_abs)/r

# Filtros e erro relativo.
filt = fr.Integral(r,c)
x1 = filt.int10(r,c) 
erros=(np.abs(x1-f)/x1)*100

# Filtro J0/J1. 120 ou 140 pontos (Guptasarma e Singh, 1997) chamado pela rotina. =====================================
kgs_abs2 = []
n2 = len(gs_pes_J1140)
for ii in range(1,n2+1):
    gs_abs_J1140 = (s1_J1140 + (ii-1)*del_J1140)
    lamb = (1/r)*10**(gs_abs_J1140)
    k = np.exp(-c*lamb)   
    kgs_abs2.append(k)
    
f2 = np.dot(gs_pes_J1140,kgs_abs2)/r

# Filtros e erro relativo.
filt2 = fr.Integral(r,c)
x2 = filt2.int10(r,c) 
erros2=(np.abs(x2-f2)/x2)*100

# Valor real com r variando. =========================================================================================
kgs_abs_real = []
bess = jv(1,r*lamb)  
gs_pes_real = (bess)

n2 = len(gs_pes_real)
for ii in range(1,n2+1):
    gs_abs_J1140 = (s1_J1140 + (ii-1)*del_J1140)
    lambr = (1/r)*10**(gs_abs_J1140)
    kr = np.exp(-c*lamb)   
    kgs_abs_real.append(kr)

f_real = np.dot(gs_pes_real,kgs_abs_real)/r

filt3 = fr.Integral(r,c)
x3 = filt3.int10(r,c)
fx3 = x3/r
erro_real=(np.abs(fx3-f_real)/fx3)*100

# Valor da quadratura gaussiana com r variando. ======================================================================
def func(x): 
        return mt.exp(-c*x)*jv(1,10*x)

a, b = 0,10
w1 = 1 
w2 = 1
z1 = -1/mt.sqrt(3)
z2 = 1/mt.sqrt(3)
x1 = (b-a)/2*z1+(b+a)/2
x2 = (b-a)/2*z2+(b+a)/2
quad = (b-a)/2*(w1*func(x1)+w2*func(x2))
valor_quad = quad/r
erro_quad=(np.abs(x1-valor_quad)/x1)*100

print('Valores da integral (10), para o filtro de 47 são = ', f)
print('Valores da integral (10), para o filtro de 140 são = ', f2)
print('Valores reais da integral (10), são = ', f_real)
print('Valores da integral (10), pela Quadratura Gaussiana são = ', valor_quad)
plt.figure(1)
plt.plot(r, f_real, linewidth = 4, label = 'Integral (10) - Real')
plt.plot(r, valor_quad,'-', linewidth = 4, label = 'Integral (10) - Quad. Gauss')
plt.plot(r, f,'-o', label = 'Integral (10) - Filtro 47')
plt.plot(r, f2,'--', label = 'Integral (10) - Filtro 140')
plt.legend()
plt.title('Integral (10)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

plt.figure(2)
plt.plot(r, erro_real,'-o', linewidth = 4, label = 'Integral (10) - Real')
plt.plot(r, erro_quad,'-', label = 'Integral (10) - Quad. Gauss')
plt.plot(r, erros,'-o', label = 'Integral (10) - Filtro 61')
plt.plot(r, erros2,'--', label = 'Integral (10) - Filtro 120')
plt.legend()
plt.title('Integral (10)')
plt.xscale('log')
plt.yscale('log')
plt.ylabel('Erro Relativo')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()
