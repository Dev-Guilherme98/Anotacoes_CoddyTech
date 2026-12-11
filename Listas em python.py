#Listas em python

# 1. Definição: uma lista é uma coleção ordenada e mutável de elementos, escrita entre colchetes e separada por vírgulas. Ela pode guardar itens de tipos diferentes e permite adicionar, remover e alterar elementos. Exemplo:
my_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g'] # nome da lista = [itens da lista] 
len(my_list) # função de acesso ao índice, começando em 0 como índice[1]    

# 2. Desafio fácil: crie uma função chamada sum_elements que receba uma lista como argumento e imprima a soma de todos os elementos da lista.
def sum_elements(lst):
    total = 0  # acumulador da soma
    for i in range(len(lst)):  # percorre os índices da lista
        total += lst[i]  # soma o elemento da posição i
    print(total)  # mostra o resultado na tela
