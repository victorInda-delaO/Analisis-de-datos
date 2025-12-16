import pandas as pd
import matplotlib.pyplot as plt

archivo_csv = "datos.csv"
try:
    df = pd.read_csv(archivo_csv, encoding="latin-1")
    print(f"Archivo '{archivo_csv}' cargando correctamente.\n")
except FileNotFoundError:
    print(f"Error: Archivo '{archivo_csv}' no encontrado.")
    exit()

    print("Primeras 5 filas del dataset:")
    print(df.head(), "\n")

    print("Estadisticas descriptivas:")
    print(df.describe(), "\n")

    print("Columnas del dataset:")
    print(df.columns, "\n")

columnas_numericas = df.select_dtypes(include='number').columns
if len(columnas_numericas) == 0:
    print("no hay columnas numericas para graficar")
else:
    columna = columnas_numericas[0]
    plt.figure(figsize=(10,6))
    plt.hist(df[columna], bins=10, color='skyblue', edgecolor='black')
    plt.title(f'Histograma de {columna}')
    plt.xlabel(columna)
    plt.ylabel('Frecuencia')
    plt.tight_layout()
    plt.savefig("Histograma.png")
    plt.show()

    carpeta_script = os.path.dirname(os.path.abspath(__file__))
    ruta_salida = os.path.join(carpeta_script, "histograma.png")

    plt.savefig(ruta_salida)
    plt.show()
    
print(f"Grafico generado y guardado como 'histograma.png'.")
