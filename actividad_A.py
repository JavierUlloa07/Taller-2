
import numpy as np
import matplotlib.image as mpimg
import time

# Iniciar el cronometro
inicio = time.perf_counter()

# 1. Cargar la imagen
imagen = mpimg.imread("data/cria-leopardo-nieves.png")

# Convertir los valores a formato RGB de 0 a 255
if np.issubdtype(imagen.dtype, np.floating):
    if imagen.max() <= 1:
        imagen = np.rint(imagen * 255).astype(np.uint8)
    else:
        imagen = np.rint(imagen).astype(np.uint8)

# Obtener los canales RGB
rgb = imagen[:, :, :3]

# 2. Obtener los colores unicos y contar sus frecuencias
colores, indices, frecuencias = np.unique(
    rgb.reshape(-1, 3),
    axis=0,
    return_inverse=True,
    return_counts=True
)

# Ordenar los colores de mayor a menor frecuencia
orden = np.argsort(frecuencias)[::-1]

# Mostrar el color mas frecuente
color_frecuente = colores[orden[0]]
print("Color RGB mas frecuente:", color_frecuente)
print("Frecuencia:", frecuencias[orden[0]])

# 3. Obtener los diez colores mas frecuentes
top_10 = colores[orden[:10]]

print("\nLos 10 colores mas frecuentes:")
for i, posicion in enumerate(orden[:10]):
    print(i + 1, colores[posicion], "Frecuencia:", frecuencias[posicion])

# 4. Sustituir los diez colores por azul RGB
mascara = np.isin(indices, orden[:10]).reshape(rgb.shape[:2])

imagen_resultado = imagen.copy()
imagen_resultado[:, :, :3][mascara] = [0, 0, 255]

# 5. Guardar la nueva imagen
mpimg.imsave("data/cria-leopardo-azul.png", imagen_resultado)

# 6. Calcular el tiempo de ejecucion
fin = time.perf_counter()
tiempo = fin - inicio

print("\nImagen modificada y guardada correctamente.")
print("Tiempo de ejecucion:", round(tiempo, 4), "segundos")
