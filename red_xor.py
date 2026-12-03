import math
import random

entradas = [[0,0], [0,1],[1,0],[1,1]]
salidasXOR = [0,1,1,0]


w1=random.uniform(-1,1)
w2=random.uniform(-1,1)
b1=random.uniform(-1,1)

w3=random.uniform(-1,1)
w4=random.uniform(-1,1)
b2=random.uniform(-1,1)

w5=random.uniform(-1,1)
w6=random.uniform(-1,1)
b3=random.uniform(-1,1)

lr = 0.5

def sigmoide(x):
    return 1 / (1 + math.exp(-x))

def neurona1(x1,x2):
    suma = x1*w1+x2*w2+b1
    return sigmoide(suma)
def neurona2(x1,x2):
    suma = x1*w3+x2*w4+b2
    return sigmoide(suma)
def neurona3(neurona1, neurona2):
    suma = neurona1*w5+neurona2*w6+b3
    return sigmoide(suma)

for etapa in range(10000):
    for con, (i, j) in enumerate(entradas):
        h1 =  neurona1(i,j)
        h2 =  neurona2(i,j)
        pred = neurona3(h1, h2)
        culpa3 = (pred - salidasXOR[con]) * pred * (1 - pred)
        culpa1 = culpa3 * w5 * h1 * (1 - h1)
        culpa2 = culpa3 * w6 * h2 * (1 - h2)
        w5 = w5 - lr*culpa3*h1
        w6 = w6 - lr*culpa3*h2
        b3 = b3 - lr*culpa3
        
        w1= w1 - lr*culpa1*i
        w2= w2 - lr*culpa1*j
        b1= b1 - lr*culpa1
        
        w3= w3 - lr*culpa2*i
        w4= w4 - lr*culpa2*j
        b2= b2 - lr*culpa2
        
print("XOR entrenado:")
for con, (i, j) in enumerate(entradas):
    h1 = neurona1(i, j)
    h2 = neurona2(i, j)
    pred = neurona3(h1, h2)
    print("Entradas: " + str(i) + " " + str(j) + " Resultado: " + str(round(pred, 2)) + " Esperado: " + str(salidasXOR[con]))
