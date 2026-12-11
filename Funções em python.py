#Funções em python

#1. Definição: uma função é um bloco de código com nome que executa uma tarefa específica e pode ser reutilizado sempre que for chamado. Ela é criada com a palavra def, pode receber valores (parâmetros) e pode devolver um resultado com return. Exemplo:
def function_name(): #declaração da função
    code_here #corpo da função (identado)
function_name() #chamada da função

#2. Escreva um programa que receba um número n como entrada com input() e execute a função hello_function() n vezes
def hello_function(): #declaração da função
    print("Hello Function!") #corpo da função (identado)
n = int(input()) #variável acumuladora
for i in range(n): #laço de repetição for
    hello_function() #retorno da função
