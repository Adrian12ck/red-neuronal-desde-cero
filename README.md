# Red neuronal desde cero

Red neuronal pequeña hecha en Python sin librerías (ni NumPy ni PyTorch), para entender cómo aprende una red por dentro.

Aprende la puerta lógica XOR. La elegí porque una sola neurona no puede resolverla: hace falta al menos una capa oculta.

## Cómo funciona

- 2 entradas, 2 neuronas en la capa oculta y 1 de salida
- Función de activación sigmoide
- Retropropagación hecha a mano: calculo el error de la salida, lo reparto hacia atrás a las neuronas ocultas y actualizo cada peso y bias
- 10.000 vueltas de entrenamiento con learning rate 0.5

## Cómo ejecutarlo

    python red_xor.py

Salida de ejemplo:

    Entradas: 0 0 Resultado: 0.03 Esperado: 0
    Entradas: 0 1 Resultado: 0.97 Esperado: 1
    Entradas: 1 0 Resultado: 0.97 Esperado: 1
    Entradas: 1 1 Resultado: 0.04 Esperado: 0

A veces, por los pesos aleatorios del principio, se queda atascada cerca de 0.5. Si pasa, basta con volver a ejecutarlo.
