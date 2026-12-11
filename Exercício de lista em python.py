#Desafio fácil - Python - Lista

#Criei uma função chamada sum_elements que recebeu uma lista como argumento e imprimi a soma de todos os elementos da lista.

def sum_elements(lst):
    total = 0  # acumulador da soma
    for i in range(len(lst)):  # percorre os índices da lista
        total += lst[i]  # soma o elemento da posição i
    print(total)  # mostra o resultado na tela
