#Estruturas de decisão em Python

#1. Definição: estruturas de decisão permitem que o programa escolha o que executar conforme uma condição seja verdadeira (True) ou falsa (False). O bloco de cada condição é definido pela indentação (4 espaços) e a linha da condição termina com dois-pontos (:).

#Operadores de comparação: == (igual), != (diferente), > (maior), < (menor), >= (maior ou igual), <= (menor ou igual)
#Operadores lógicos: and (e), or (ou), not (não)

#2. IF: executa o bloco somente se a condição for verdadeira.
idade = 20 #definição da variável
if idade >= 18: #definição da condição
    print('Maior de idade') #saída esperada: Maior de idade

#3. IF-ELSE: executa um bloco se a condição for verdadeira e outro se for falsa.
numero = 7 #definição da variável
if numero % 2 == 0: #% retorna o resto da divisão
    print('Par') #retorno caso par
else: #caso contrário (não recebe condição)
    print('Ímpar') #saída esperada: Ímpar

#4. IF-ELSE ANINHADO: um if dentro de outro, usado quando uma decisão depende da anterior.
nota = 8 #definição da variável 1
frequencia = 60 #definição da variável 2
if nota >= 6: #primeira decisão
    if frequencia >= 75: #só é testada se a nota for suficiente
        print('Aprovado') #retorno caso as duas condições sejam verdadeiras
    else: #bloco da negação da condição secundária (presença)
        print('Reprovado por falta') #retorno caso a frequência seja insatisfatória: reprovado por falta
else: #bloco da negação da condição primária (nota)
    print('Reprovado por nota') #retorno caso a nota seja insatisfatória: reprovado por nota

#5. ELIF (else if): testa várias condições em sequência e evita muitos aninhamentos. Só o primeiro bloco verdadeiro é executado.
temperatura = 22 #definição da variável
if temperatura >= 30: #definição da condição primária
    print('Quente') #retorno caso a condição primária seja verdadeira
elif temperatura >= 18: #definição da condição secundária
    print('Agradável') #retorno caso a condição secundária seja verdadeira
else: #bloco da negação de ambas condições
    print('Frio') #retorno caso ambas condições sejam falsas

#6. Desafio fácil: crie uma função chamada classificar_numero que receba um número e imprima se ele é positivo, negativo ou zero.
def classificar_numero(n): #definição da função com um argumento 'n'
    if n > 0: #definição da condição primária
        print('Positivo') #retorno caso a condição primária seja verdadeira
    else: #mudança de bloco caso a condição primária seja falsa
        if n < 0: #condição secundária, if aninhado dentro do else
            print('Negativo') #retorno caso a condição secundária seja verdadeira
        else: #mudança de bloco caso a condição secundária seja falsa
            print('Zero') #retorno caso a condição secundária seja falsa

#exemplos:
classificar_numero(5)  #Positivo
classificar_numero(-3) #Negativo
classificar_numero(0)  #Zero
