import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import pandas as pd

from src import preprocessing
from src.modeling import eventos_maximos
from src.simulation import generar_hietograma

def main():
    # Ejecutar preprocesamiento
    print("Ejecutando preprocesamiento de datos...")
    try:
        preprocessing.run()  # Asume que tienes una función run() en preprocessing.py
    except Exception as e:
        print(f"Error en preprocesamiento: {e}")
        sys.exit(1)

    # Leer el archivo parquet generado
    parquet_path = "./data/processed/historico_lluvias.parquet"
    try:
        df = pd.read_parquet(parquet_path)
    except Exception as e:
        print(f"No se pudo leer el archivo parquet: {e}")
        sys.exit(1)

    # Listar estaciones únicas
    estaciones = df['NombreEstacion'].unique()
    print("\nEstaciones disponibles:")
    for idx, est in enumerate(estaciones):
        print(f"{idx}: {est}")

    # Solicitar selección al usuario
    seleccion = input("\nIngrese el número de la estación que desea procesar: ")
    try:
        seleccion = int(seleccion)
        if seleccion < 0 or seleccion >= len(estaciones):
            raise ValueError
        estacion_elegida = estaciones[seleccion]
    except Exception:
        print("Selección inválida. Por favor, ingrese un número válido.")
        sys.exit(1)

    print(f"\nProcesando estación: {estacion_elegida}\n")
    try:
        resultado = eventos_maximos(df, estacion=estacion_elegida)
        print("\nResultados:")
        print(resultado.to_string(index=False))
    except Exception as e:
        print(f"Error al procesar la estación: {e}")
        sys.exit(1)

    # Selección de distribución para el hietograma
    print("\nDistribuciones disponibles:")
    distros = ['Log-normal', 'Gumbel', 'Log-Pearson Tipo III']
    for i, d in enumerate(distros):
        print(f"{i}: {d}")
    seleccion_dist = input("\nIngrese el número de la distribución que desea usar para el hietograma: ")
    try:
        seleccion_dist = int(seleccion_dist)
        if seleccion_dist < 0 or seleccion_dist >= len(distros):
            raise ValueError
        distribucion_elegida = distros[seleccion_dist]
    except Exception:
        print("Selección inválida de distribución.")
        sys.exit(1)

    # Obtener el código de estación (puedes adaptar esto si tienes otra columna)
    codigo_estacion = df.loc[df['NombreEstacion'] == estacion_elegida, 'CodigoEstacion'].iloc[0] \
        if 'CodigoEstacion' in df.columns else estacion_elegida

    # Ruta al archivo de hietograma
    hietograma_path = "data/raw/hietograma.xlsx"

    # Generar hietograma de diseño y guardar resultados
    hietograma_diseño = generar_hietograma(
        resultado, distribucion_elegida, hietograma_path, codigo_estacion, output_dir="reports/"
    )

if __name__ == "__main__":
    main()