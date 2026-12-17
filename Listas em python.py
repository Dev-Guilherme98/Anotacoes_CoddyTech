#Listas em python

#1. Definição: uma lista é uma coleção ordenada e mutável de elementos, escrita entre colchetes e separada por vírgulas. Ela pode guardar itens de tipos diferentes e permite adicionar, remover e alterar elementos. Exemplo:
my_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g'] # nome da lista = [itens da lista] 
len(my_list) # função de acesso ao índice, começando em 0 como índice[1]    

#2. Desafio fácil: crie uma função chamada sum_elements que receba uma lista como argumento e imprima a soma de todos os elementos da lista.
def sum_elements(lst):
    total = 0 #acumulador da soma
    for i in range(len(lst)): #percorre os índices da lista
        total += lst[i] #soma o elemento da posição i
    print(total) #mostra o resultado na tela

#3. Modificação de elementos em listas: para modificar um elemento específico em uma lista, use seu índice:
my_list = ['a', 'b', 'c'] #lista de elementos char
my_list[1] = 'x' #modificação do elemento 'b', na posição 1, para 'x'
print(my_list)  #saída esperada: ['a', 'x', 'c']

#4. Métodos básicos de listas em Python:
append(element): #adiciona um elemento ao final da lista
reverse(): #inverte a ordem da lista
pop(index): #remove e retorna um elemento no índice especificado
sort(): #ordena a lista em ordem crescente
clear(): #remove todos os elementos da lista

#exemplos:
my_list = [1, 2, 3, 4]
my_list.append(5) #[1, 2, 3, 4, 5]
my_list.reverse() #[5, 4, 3, 2, 1]
my_list.pop(1) #remove 4 -> [5, 3, 2, 1]
my_list.sort() #[1, 2, 3, 4, 5] ordena em ordem crescente
my_list.clear() #[]

#5. Tupla: uma tupla é uma coleção ordenada e imutável (somente leitura) de elementos. Ao contrário das listas, depois de criadas, as tuplas não podem ser modificadas.
#Crie uma tupla com parênteses:
fruits = ("apple", "banana", "cherry")

#Você também pode criar uma tupla sem parênteses:
colors = "red", "green", "blue"

#Acesse os elementos da tupla usando indexação (assim como nas listas):
first_fruit = fruits[0]  # "apple"
Lembre-se: tuplas são imutáveis, então você não pode modificar os elementos:

# Isso causará um erro
# fruits[0] = "orange"
Uma tupla com um único elemento precisa de uma vírgula no final:

single_item = ("apple",)  # Isso é uma tupla
not_a_tuple = ("apple")   # Isso é uma string
