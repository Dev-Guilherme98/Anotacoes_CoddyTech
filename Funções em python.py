#Funções em python

#1. Definição: uma função é um bloco de código com nome que executa uma tarefa específica e pode ser reutilizado sempre que for chamado. Ela é criada com a palavra def, pode receber valores (parâmetros) e pode devolver um resultado com return. Exemplo:
def function_name(): #declaração da função
    code_here #corpo da função (identado)

function_name() #chamada da função

#2. Desafio fácil: crie uma função chamada sum_elements que receba uma lista como argumento e imprima a soma de todos os elementos da lista.
def sum_elements(lst):
    total = 0  # acumulador da soma
    for i in range(len(lst)):  # percorre os índices da lista
        total += lst[i]  # soma o elemento da posição i
    print(total)  # mostra o resultado na tela
