from filtint_routine import gs_pes_J0120, del_J0120, s1_J0120, s1_J061, del_J061, gs_pes_J061 
from filtint_routine import gs_pes_J1140, del_J1140, s1_J1140, s1_J147, del_J147, gs_pes_J147
import filtint_routine as fr
import numpy as np
import matplotlib.pyplot as plt

c = 1
r = np.logspace(-2,4, num = 50)

# ====================== INTEGRAL 4 ==========================================

# Filtro J0/J1. 61 ou 47 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs = []
n = len(gs_pes_J061) 
for i in range(1,n+1): 
    lambn = (1/r)*10**(s1_J061+(i-1)*del_J061)
    klamb = np.exp(-c*lambn) 
    kgs_abs.append(klamb) 

f = np.dot(gs_pes_J061,kgs_abs)/r 

# Filtros e erro relativo.
filt = fr.Integral(r,c)
x1 = filt.int4(r,c)/r
erros=(np.abs(x1-f)/x1)*100

# Filtro J0/J1. 120 ou 140 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs2 = []
n2 = len(gs_pes_J0120)
for ii in range(1,n2+1):
    gs_abs_J0120 = (s1_J0120 + (ii-1)*del_J0120)
    lamb = (1/r)*10**(gs_abs_J0120)
    k = np.exp(-c*lamb)   
    kgs_abs2.append(k)
    
f2 = np.dot(gs_pes_J0120,kgs_abs2)/r

# Filtros e erro relativo.
filt2 = fr.Integral(r,c)
x2 = filt2.int4(r,c)/r 
erros2=(np.abs(x2-f2)/x2)*100

# Valor real com r variando.
filt3 = fr.Integral(r,c)
f3 = filt3.int4(r,c)
f3r = f3/r
erro_real=(np.abs(f3r-f3)/f3r)*100

# Quadratura Gaussiana com r variando.
valor_quad = 0.099503/r
erro_quad=(np.abs(x1-valor_quad)/x1)*100

print('Valores da integral (4), para o filtro de 61 são = ', f)
print('Valores da integral (4), para o filtro de 120 são = ', f2)
print('Valores reais da integral (4), são = ', f3)
print('Valores da integral (4), pela Quadratura Gaussiana são = ', valor_quad)
plt.figure(1)
plt.loglog(r, f3, linewidth = 6, label = 'Integral (4) - Real')
plt.loglog(r, valor_quad,'--', label = 'Integral (4) - Quad. Gauss')
plt.loglog(r, f,'o', label = 'Integral (4) - Filtro 61')
plt.loglog(r, f2,'--', label = 'Integral (4) - Filtro 120')
plt.legend()
plt.title('Integral (4)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

plt.figure(2)
plt.loglog(r, erro_real,'-o', linewidth = 6, label = 'Integral (4) - Real')
plt.loglog(r, erro_quad,'-', label = 'Integral (4) - Quad. Gauss')
plt.loglog(r, erros,'-o', label = 'Integral (4) - Filtro 61')
plt.loglog(r, erros2,'--', label = 'Integral (4) - Filtro 120')
plt.legend()
plt.title('Integral (4)')
plt.xscale('log')
plt.yscale('log')
plt.ylabel('Erro Relativo')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

# ====================== INTEGRAL 6 ==========================================

# Filtro J0/J1. 61 ou 47 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs = []
n = len(gs_pes_J061) 
for i in range(1,n+1): 
    lambn = (1/r)*10**(s1_J061+(i-1)*del_J061)
    klamb = lambn*np.exp(-c*lambn) 
    kgs_abs.append(klamb) 

f = np.dot(gs_pes_J061,kgs_abs)/r 

# Filtros e erro relativo.
filt = fr.Integral(r,c)
x1 = filt.int6(r,c)/r
erros=(np.abs(x1-f)/x1)*100

# Filtro J0/J1. 120 ou 140 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs2 = []
n2 = len(gs_pes_J0120)
for ii in range(1,n2+1):
    gs_abs_J0120 = (s1_J0120 + (ii-1)*del_J0120)
    lamb = (1/r)*10**(gs_abs_J0120)
    k = lamb*np.exp(-c*lamb)   
    kgs_abs2.append(k)
    
f2 = np.dot(gs_pes_J0120,kgs_abs2)/r

# Filtros e erro relativo.
filt2 = fr.Integral(r,c)
x2 = filt2.int6(r,c)/r 
erros2=(np.abs(x2-f2)/x2)*100

# Valor real com r variando.
filt3 = fr.Integral(r,c)
f3 = filt3.int6(r,c)
f3r = f3/r
erro_real=(np.abs(f3r-f3)/f3r)*100

# Quadratura Gaussiana com r variando.
valor_quad = 0.000981/r
erro_quad=(np.abs(x1-valor_quad)/x1)*100

print('Valores da integral (6), para o filtro de 61 são = ', f)
print('Valores da integral (6), para o filtro de 120 são = ', f2)
print('Valores reais da integral (6), são = ', f3)
print('Valores da integral (6), pela Quadratura Gaussiana são = ', valor_quad)
plt.figure(3)
plt.loglog(r, f3, linewidth = 6, label = 'Integral (6) - Real')
plt.loglog(r, valor_quad,'--', label = 'Integral (6) - Quad. Gauss')
plt.loglog(r, f,'o', label = 'Integral (6) - Filtro 61')
plt.loglog(r, f2,'--', label = 'Integral (6) - Filtro 120')
plt.legend()
plt.title('Integral (6)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

plt.figure(4)
plt.loglog(r, erro_real,'-o', linewidth = 6, label = 'Integral (6) - Real')
plt.loglog(r, erro_quad,'-', label = 'Integral (6) - Quad. Gauss')
plt.loglog(r, erros,'-o', label = 'Integral (6) - Filtro 61')
plt.loglog(r, erros2,'--', label = 'Integral (6) - Filtro 120')
plt.legend()
plt.title('Integral (6)')
plt.xscale('log')
plt.yscale('log')
plt.ylabel('Erro Relativo')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

# ====================== INTEGRAL 8 ==========================================

# Filtro J0/J1. 61 ou 47 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs = []
n = len(gs_pes_J147) 
for i in range(1,n+1): 
    lambn = (1/r)*10**(s1_J147+(i-1)*del_J147)
    klamb = lambn*np.exp(-c*lambn) 
    kgs_abs.append(klamb) 

f = np.dot(gs_pes_J147,kgs_abs)/r 

# Filtros e erro relativo.
filt = fr.Integral(r,c)
x1 = filt.int8(r,c)/r
erros=(np.abs(x1-f)/x1)*100

# Filtro J0/J1. 120 ou 140 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs2 = []
n2 = len(gs_pes_J1140)
for ii in range(1,n2+1):
    gs_abs_J1140 = (s1_J1140 + (ii-1)*del_J1140)
    lamb = (1/r)*10**(gs_abs_J1140)
    k = lamb*np.exp(-c*lamb)   
    kgs_abs2.append(k)
    
f2 = np.dot(gs_pes_J1140,kgs_abs2)/r

# Filtros e erro relativo.
filt2 = fr.Integral(r,c)
x2 = filt2.int8(r,c)/r 
erros2=(np.abs(x2-f2)/x2)*100

# Valor real com r variando.
filt3 = fr.Integral(r,c)
f3 = filt3.int8(r,c)
f3r = f3/r
erro_real=(np.abs(f3r-f3)/f3r)*100

# Quadratura Gaussiana com r variando.
valor_quad = 0.009851/r
erro_quad=(np.abs(x1-valor_quad)/x1)*100

print('Valores da integral (8), para o filtro de 47 são = ', f)
print('Valores da integral (8), para o filtro de 140 são = ', f2)
print('Valores reais da integral (8), são = ', f3)
print('Valores da integral (8), pela Quadratura Gaussiana são = ', valor_quad)
plt.figure(5)
plt.loglog(r, f3, linewidth = 6, label = 'Integral (8) - Real')
plt.loglog(r, valor_quad,'--', label = 'Integral (8) - Quad. Gauss')
plt.loglog(r, f,'o', label = 'Integral (8) - Filtro 47')
plt.loglog(r, f2,'--', label = 'Integral (8) - Filtro 140')
plt.legend()
plt.title('Integral (8)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

plt.figure(6)
plt.loglog(r, erro_real,'-o', linewidth = 6, label = 'Integral (8) - Real')
plt.loglog(r, erro_quad,'-', label = 'Integral (8) - Quad. Gauss')
plt.loglog(r, erros,'-o', label = 'Integral (8) - Filtro 47')
plt.loglog(r, erros2,'--', label = 'Integral (8) - Filtro 140')
plt.legend()
plt.title('Integral (8)')
plt.xscale('log')
plt.yscale('log')
plt.ylabel('Erro Relativo')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

# ====================== INTEGRAL 10 ==========================================

# Filtro J0/J1. 61 ou 47 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

kgs_abs = []
n = len(gs_pes_J147) 
for i in range(1,n+1): 
    lambn = (1/r)*10**(s1_J147+(i-1)*del_J147)
    klamb = np.exp(-c*lambn) 
    kgs_abs.append(klamb) 

f = np.dot(gs_pes_J147,kgs_abs)/r 

# Filtros e erro relativo.
filt = fr.Integral(r,c)
x1 = filt.int10(r,c)/r
erros=(np.abs(x1-f)/x1)*100

# Filtro J0/J1. 120 ou 140 pontos (Guptasarma e Singh, 1997) chamado pela rotina.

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
x2 = filt2.int10(r,c)/r 
erros2=(np.abs(x2-f2)/x2)*100

# Valor real com r variando.
filt3 = fr.Integral(r,c)
f3 = filt3.int10(r,c)
f3r = f3/r
erro_real=(np.abs(f3r-f3)/f3r)*100

# Quadratura Gaussiana com r variando.
valor_quad = 0.090049/r
erro_quad=(np.abs(x1-valor_quad)/x1)*100

print('Valores da integral (10), para o filtro de 47 são = ', f)
print('Valores da integral (10), para o filtro de 140 são = ', f2)
print('Valores reais da integral (10), são = ', f3)
print('Valores da integral (10), pela Quadratura Gaussiana são = ', valor_quad)
plt.figure(7)
plt.loglog(r, f3, linewidth = 6, label = 'Integral (10) - Real')
plt.loglog(r, valor_quad,'--', label = 'Integral (10) - Quad. Gauss')
plt.loglog(r, f,'o', label = 'Integral (10) - Filtro 47')
plt.loglog(r, f2,'--', label = 'Integral (10) - Filtro 140')
plt.legend()
plt.title('Integral (10)')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()

plt.figure(8)
plt.loglog(r, erro_real,'-o', linewidth = 6, label = 'Integral (10) - Real')
plt.loglog(r, erro_quad,'-', label = 'Integral (10) - Quad. Gauss')
plt.loglog(r, erros,'-o', label = 'Integral (10) - Filtro 47')
plt.loglog(r, erros2,'--', label = 'Integral (10) - Filtro 140')
plt.legend()
plt.title('Integral (10)')
plt.xscale('log')
plt.yscale('log')
plt.ylabel('Erro Relativo')
plt.xlabel('Log10(r)')
plt.grid()
plt.show()