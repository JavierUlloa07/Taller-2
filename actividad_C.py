
import numpy as np
from tqdm import tqdm

# 1. Crear 100 matrices aleatorias de 3x3
matrices = [np.random.rand(3, 3) for _ in range(100)]

# 2. Multiplicar cada matriz por las siguientes
resultados = []

for i in tqdm(range(len(matrices) - 1), desc="Multiplicando matrices"):

    for j in range(i + 1, len(matrices)):

        resultado = np.dot(matrices[i], matrices[j])

        resultados.append(resultado)

# 3. Mostrar los resultados
print("\nMultiplicaciones realizadas:", len(resultados))

print("\nEjemplo de la primera multiplicacion:")
print(resultados[0])

print("\nEjemplo de la ultima multiplicacion:")
print(resultados[-1])
