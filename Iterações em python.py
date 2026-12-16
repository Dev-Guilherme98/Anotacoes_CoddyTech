#Iteração sobre elementos e sequências em Python

#1. Definição: iterar é percorrer os itens de uma sequência (lista, tupla, string, range), um de cada vez. O laço mais usado para isso é o for.
my_list = ['a', 'b', 'c']
for item in my_list: #item recebe um elemento por vez (item é a variável iteradora)
    print(item) #saída esperada: a, b, c (um por linha)

#2. Desafio fácil: crie uma função chamada contar_pares que receba uma lista de números e imprima quantos são pares.
def contar_pares(lst): #função com um argumento sendo uma lista
    total = 0 #contador
    for numero in lst:
        if numero % 2 == 0: #resto 0 significa par
            total += 1 
    print(total)

contar_pares([1, 2, 3, 4, 6]) #saída esperada: 3

#3. Iteração em outras sequências:
for numero in (10, 20, 30): #tupla
    print(numero) #10, 20, 30

for letra in 'Python': #string: percorre cada caractere
    print(letra) #P, y, t, h, o, n

#4. range(): gera uma sequência de números. O valor final não é incluído.
for i in range(5): #range(fim)
    print(i) #0, 1, 2, 3, 4

for i in range(2, 10, 2): #range(início, fim, passo)
    print(i) #2, 4, 6, 8

#5. Iteração por índice: útil quando é preciso alterar os elementos da lista.
precos = [10, 20, 30]
for i in range(len(precos)):
    precos[i] = precos[i] * 2
print(precos) #[20, 40, 60]

#6. enumerate(): fornece o índice e o elemento ao mesmo tempo.
for indice, item in enumerate(my_list):
    print(indice, item) #0 a, 1 b, 2 c

#7. zip(): percorre duas ou mais sequências em paralelo, parando na menor.
nomes = ['Ana', 'Bia']
notas = [8, 9]
for nome, nota in zip(nomes, notas):
    print(nome, nota) #Ana 8, Bia 9

#8. WHILE: repete enquanto a condição for verdadeira.
i = 0
while i < len(my_list):
    print(my_list[i]) #a, b, c
    i += 1 #sem o incremento, o laço nunca termina

#9. Controle do laço:
for n in range(10):
    if n == 2:
        continue #pula para a próxima repetição
    if n == 5:
        break #encerra o laço
    print(n) #0, 1, 3, 4

#10. O método split() divide uma string em uma lista de substrings com base em um delimitador.

#Divisão por espaços em branco:
text = "apple banana cherry"
fruits = text.split()
print(fruits)
#['apple', 'banana', 'cherry']

#Divisão usando um delimitador específico:
data = "john,25,new york"
data = data.split(',')
print(data)
# ['john', '25', 'new york']

#11. O método join() combina os elementos de um iterável em uma única string. Ele é chamado na string separadora (o texto colocado entre os itens) e recebe a lista como argumento: separator.join(list).

#Junção básica:
words = ['Hello', 'World', 'Python']
text = ' '.join(words)
print(text)
# "Hello World Python"

#Junção com um separador diferente:
fruits = ['apple', 'banana', 'cherry']
line = ','.join(fruits)
print(line)
# "apple,banana,cherry"
