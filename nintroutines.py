def trapez (f, a, b, n):               # Regra do Trapézio.
    h = (b - a) / n                    # Altura "h" a partir dos limites de integração de input.
    soma = 0                           # Criando um somatório, com valor inicial 0.
    for k in range (1, n):
        soma += f(a + k * h)           # Adicionando termos no somatório. 
    soma *= 2                          # Multiplicando os termos por 2.
    soma += (f(a) + f(b))              # Colocando os ultimos termos.
    return (h/2)*(soma)
# --------------------------------------------------------------------------------------------------------------------------    
def simpson (f, a, b, n):              # Regra de Simpson. 
    h = (b - a) / n                    # Altura "h" a partir dos limites de integração de input.
    soma_impar, soma_par = 0,0
    for k in range (1, n, 2):
        soma_impar += f(a + k * h)
    for k in range (2, n, 2):
        soma_par += f(a + k * h)
    return (h/3)*(f(a) + 4 * soma_impar + 2 * soma_par + f(b))
# --------------------------------------------------------------------------------------------------------------------------        
# --------------------------------------------------------------------------------------------------------------------------            
