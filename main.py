import pandas as pd
import os
import matplotlib.pyplot as plt

ruta = os.path.join(os.path.dirname(__file__), "peliculas.csv")

try:
    df = pd.read_csv(ruta)
    
    print(df)
    print(df.sort_values(by="puntuacion", ascending=False))
    print(df["genero"].value_counts())
    print("Duración media:", df["duracion"].mean())
    
    # Ejemplo de visualización
    df["genero"].value_counts().plot(kind="bar")
    plt.title("Películas por género")
    plt.xlabel("Género")
    plt.ylabel("Cantidad")
    plt.tight_layout()
    plt.show()
    
except FileNotFoundError:
    print(f"Error: No se encontró el archivo {ruta}")
except Exception as e:
    print(f"Error al procesar el archivo: {e}")