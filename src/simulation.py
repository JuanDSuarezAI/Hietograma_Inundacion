import pandas as pd
import matplotlib.pyplot as plt
import os

def generar_hietograma(df_result, distribucion, hietograma_path, codigo_estacion, output_dir="reports/"):
    """
    Genera el hietograma de diseño para la distribución y periodo de retorno seleccionados.
    Guarda el archivo Excel y la gráfica en la carpeta de reportes.
    """
    # Leer el archivo de distribución porcentual de lluvias
    hietograma = pd.read_excel(hietograma_path)
    hietograma_diseño = hietograma.copy()
    hietograma_diseño['Tiempo (min)'] = hietograma_diseño['Tiempo (min)'] / 60

    # Extraer los valores máximos de lluvia para cada periodo de retorno desde df_result
    # Se asume que la columna 'Periodo de Retorno (años)' tiene los valores 30, 50, 100
    # y las columnas de distribución son 'Log-normal', 'Gumbel', 'Log-Pearson Tipo III'
    valores = {}
    for periodo in [30, 50, 100]:
        val = df_result.loc[df_result['Periodo de Retorno (años)'] == periodo, distribucion]
        if not val.empty:
            valores[periodo] = float(val.iloc[0])
        else:
            valores[periodo] = None

    # Multiplicar la columna de cada periodo por el valor máximo correspondiente
    columnas_periodo = {
        30: 'Período de Retorno (30 años)',
        50: 'Período de Retorno (50 años)',
        100: 'Período de Retorno (100 años)'
    }
    for periodo in [30, 50, 100]:
        col = columnas_periodo[periodo]
        if col in hietograma_diseño.columns and valores[periodo] is not None:
            hietograma_diseño[col] = hietograma_diseño[col] * valores[periodo]
    columnas_periodo = {
        30: 'Período de Retorno ( 30 años)',
        50: 'Período de Retorno (50 años)',
        100: 'Período de Retorno (100 años)'
    }
    # Definir 'x' como la columna de tiempo en horas
    x = hietograma_diseño['Tiempo (min)']
    plt.figure(figsize=(10, 5))
    for periodo in [100, 50, 30]:
        col = f'Período de Retorno ({periodo} años)'
        if col in hietograma_diseño.columns:
            plt.plot(x, hietograma_diseño[col], label=f'Período de Retorno ({periodo} años)', linewidth=1)
    plt.legend()
    plt.ylabel('Precipitación [mm]')
    plt.xlabel('Tiempo de lluvia [Hora]')
    plt.xticks(range(int(min(x)), int(max(x))+1, 2))
    plt.xlim(0, 24)
    plt.title(f'Hietograma de diseño - Estación {codigo_estacion} - {distribucion}')
    plt.tight_layout()

    # Crear carpeta de salida si no existe
    os.makedirs(output_dir, exist_ok=True)

    # Guardar Excel y gráfica
    excel_path = os.path.join(output_dir, f"{codigo_estacion}_hietograma_diseño.xlsx")
    fig_path = os.path.join(output_dir, f"{codigo_estacion}_hietograma_diseño.png")
    hietograma_diseño.to_excel(excel_path, index=False)
    plt.savefig(fig_path)
    plt.close()

    print(f"Hietograma guardado en: {excel_path}")
    print(f"Gráfica guardada en: {fig_path}")

    return hietograma_diseño