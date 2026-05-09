import numpy as np
import matplotlib.pyplot as plt

# Vamos a crear una Lista de Datos
data = [10,15,15,18,20,25,30,30,30,35,40]

# Vamos a calcular los Cuartiles
Q1 = np.percentile(data,25)
Q2 = np.percentile(data,50)
Q3 = np.percentile(data,75)
print(f"Primer Cuartil {Q1}")
print(f"Mediana o Segunco Cuartil {Q2}")
print(f"Tercer Cuartil {Q3}")

# Vamos a crear el Boxplot
plt.boxplot(data,vert=False)
plt.title("Boxplot de lo Datos")
plt.xlabel("Valor")
plt.show()