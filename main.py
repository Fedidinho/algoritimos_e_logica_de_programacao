import subprocess
from operaçoes import *
#ou 'import operações' com o ALL

def encerra():
    print(f'Encenrrando programa... ')
    
nome = input("Digite seu nome: ")
sobreNome = input("Digite seu sobreNome: ")    
    
def incialização(nome, sobreNome): 
    print(f'Bem vindo a sua calculadora {nome} {sobreNome}')
        
incialização(nome, sobreNome);

desejaContinuar = input('deseja fazer um cálculo S/N:')

while (desejaContinuar.upper() == 'S'): 
    
    numeroUm = float(input("insira o primeiro numero: "))
    numeroDois = float(input("insira o segundo numero: "))
    print('Escoha a operação: ')
    print(f'1 - Somar')
    print(f'2 - subtrair')
    print(f'3 - dividir')
    print(f'4 - multiplicar')

    operação = str(input("Qual operação: "))
    resultado = None

    if operação == '1' or operação.upper() == 'SOMA':
        resultado = somar(numeroUm, numeroDois)
    elif operação == '2' or operação.upper()  == 'SUBTRAIR':
        resultado = subtrair(numeroUm, numeroDois)
    elif operação == '3' or operação.upper()  == 'DIVIDIR':
        resultado = dividir(numeroUm, numeroDois)
    elif operação == '4' or operação.upper()  == 'MULTIPLICAR':
        resultado = multiplicar(numeroUm, numeroDois)
        
    print(f'O resultado é {resultado:.2f}')
    desejaContinuar = input('Deseja continuar S/N: ').upper()
    
    subprocess.run('cls', shell=True) #Limpa o terminal
    
    if desejaContinuar != 'S':
        break
        
encerra();
    
        
