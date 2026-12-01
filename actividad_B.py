
import numpy as np
# EXPLICACION DE LAS FUNCIONES

# np.clip():
# Permite limitar los valores dentro de un rango.
# Los valores inferiores al minimo se sustituyen por el minimo
# y los superiores al maximo se sustituyen por el maximo.

# np.rint():
# Redondea los valores al numero entero mas cercano.
# Para redondear a dos decimales, multiplicamos por 100,
# aplicamos np.rint() y dividimos nuevamente entre 100.

# 1. Leer los datos del archivo CSV
datos = np.genfromtxt(
    "data/cierres.csv",
    delimiter=",",
    skip_header=1
)

# 2. Recortar los valores entre 95 y 105 euros
datos_aceptables = np.clip(datos, 95.0, 105.0)

# 3. Redondear los valores a dos decimales
datos_redondeados = np.rint(datos_aceptables * 100) / 100

# 4. Guardar los resultados en un nuevo CSV
np.savetxt(
    "data/cierre_aceptable.csv",
    datos_redondeados,
    delimiter=",",
    fmt="%.2f",
    header="cierre",
    comments=""
)

# 5. Mostrar algunos resultados
print("Primeros valores originales:")
print(datos[:10])

print("\nPrimeros valores corregidos:")
print(datos_redondeados[:10])

print("\nArchivo cierre_aceptable.csv creado correctamente.")
