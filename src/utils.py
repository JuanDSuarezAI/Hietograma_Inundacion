import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def plot_distributions(data, param_lognormal, param_gumbel, param_pearson3):
    x = np.linspace(min(data), max(data), 100)
    pdf_lognormal = stats.lognorm.pdf(x, *param_lognormal)
    pdf_gumbel = stats.gumbel_r.pdf(x, *param_gumbel)
    pdf_pearson3 = stats.pearson3.pdf(x, *param_pearson3)

    plt.hist(data, bins=10, density=True, alpha=0.5, label='Datos originales')
    plt.plot(x, pdf_lognormal, 'r-', label='Log-normal')
    plt.plot(x, pdf_gumbel, 'g-', label='Gumbel')
    plt.plot(x, pdf_pearson3, 'b-', label='Log-Pearson Tipo III')
    plt.legend()
    plt.xlabel('Precipitación máxima')
    plt.ylabel('Densidad de probabilidad')
    plt.title('Ajuste de distribuciones a los datos de precipitación máxima')
    plt.show()

def format_results_table(df, ks, ad):
    # Añadir fila Kolmogorov-Smirnov
    ks_row = ['Kolmogorov-Smirnov'] + [round(val, 4) for val in ks]
    # Añadir fila Anderson-Darling
    ad_row = ['Anderson-Darling'] + [round(val, 3) for val in ad]
    # Ajustar columnas
    columns = df.columns.tolist()
    # Insertar filas al final
    df_out = df.copy()
    df_out.loc[len(df_out)] = [ks_row[0]] + ks_row[1:]
    df_out.loc[len(df_out)] = [ad_row[0]] + ad_row[1:]
    return df_out