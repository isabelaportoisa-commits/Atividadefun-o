#Função calculadora
def calculadora(a,b,tipo):
    if tipo==1:
        resultado=a+b
    elif tipo==2:
        if a>b:
            resultado = a-b
        else:
            resultado = b-a
    elif tipo==3:
            resultado = a*b
    elif tipo==4:
          resultado = a/b
    else:
          resultado = 0
    return resultado

num1=float(input('insira o primeiro valor:'))
num2=float(input('insira o segundo valor:'))
operacao=int(input('Insira 1 para soma, 2 para subtração,3 para multiplicação e 4 para divisão:'))
print(calculadora(num1,num2,operacao))

