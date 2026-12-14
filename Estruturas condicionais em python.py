#Estruturas de decisão em Python

#1. Definição: estruturas de decisão permitem que o programa escolha o que executar conforme uma condição seja verdadeira (True) ou falsa (False). O bloco de cada condição é definido pela indentação (4 espaços) e a linha da condição termina com dois-pontos (:).

#Operadores de comparação: == (igual), != (diferente), > (maior), < (menor), >= (maior ou igual), <= (menor ou igual)
#Operadores lógicos: and (e), or (ou), not (não)

#2. IF: executa o bloco somente se a condição for verdadeira.
idade = 20
if idade >= 18: #condição
    print('Maior de idade') #saída esperada: Maior de idade

#3. IF-ELSE: executa um bloco se a condição for verdadeira e outro se for falsa.
numero = 7
if numero % 2 == 0: #% retorna o resto da divisão
    print('Par')
else: #caso contrário (não recebe condição)
    print('Ímpar') #saída esperada: Ímpar

#4. IF-ELSE ANINHADO: um if dentro de outro, usado quando uma decisão depende da anterior.
nota = 8
frequencia = 60
if nota >= 6: #primeira decisão
    if frequencia >= 75: #só é testada se a nota for suficiente
        print('Aprovado')
    else:
        print('Reprovado por falta') #saída esperada: Reprovado por falta
else:
    print('Reprovado por nota')

#5. ELIF (else if): testa várias condições em sequência e evita muitos aninhamentos. Só o primeiro bloco verdadeiro é executado.
temperatura = 22
if temperatura >= 30:
    print('Quente')
elif temperatura >= 18:
    print('Agradável') #saída esperada: Agradável
else:
    print('Frio')

#6. Desafio fácil: crie uma função chamada classificar_numero que receba um número e imprima se ele é positivo, negativo ou zero.
def classificar_numero(n):
    if n > 0:
        print('Positivo')
    else:
        if n < 0: #if aninhado dentro do else
            print('Negativo')
        else:
            print('Zero')

#exemplos:
classificar_numero(5)  #Positivo
classificar_numero(-3) #Negativo
classificar_numero(0)  #Zero
