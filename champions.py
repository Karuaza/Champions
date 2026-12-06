import numpy as np
import matplotlib.pyplot as plt
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

textos = np.loadtxt("equiposChampions.csv", delimiter=",", skiprows=1, usecols=(0, 1), dtype=str, encoding="utf-8")
numeros = np.loadtxt("equiposChampions.csv", delimiter=",", skiprows=1, usecols=(2, 3, 4, 5, 6), dtype=int)

puntos = numeros[:, 0] * 3 + numeros[:, 1] * 1

dif_goles = numeros[:, 3] - numeros[:, 4]
archivo = open("tabla_posiciones.csv", "w", encoding="utf-8")
archivo.write("equipo,pais,puntos,diferencia_goles\n")

for i in range(len(textos)):
    equipo = textos[i, 0]
    pais = textos[i, 1]
    archivo.write(f"{equipo},{pais},{puntos[i]},{dif_goles[i]}\n")

archivo.close()
equipos = textos[:, 0]

plt.figure(figsize=(10, 5))
plt.bar(equipos, puntos)
plt.title("Puntos obtenidos por equipo en la Champions League")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("grafica_puntos.png")
plt.show()