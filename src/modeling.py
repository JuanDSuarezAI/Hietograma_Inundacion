import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm

from .utils import plot_distributions, format_results_table

def eventos_maximos(df, estacion, min_count=328, periodos_retorno=[5, 10, 30, 50, 100], show_plot=True):
    df_estacion = df[df['NombreEstacion'] == estacion].copy()
    df_estacion['Fecha'] = pd.to_datetime(df_estacion['Fecha'])
    df_estacion['año'] = df_estacion['Fecha'].dt.year
    anual = df_estacion.groupby('año')['Valor'].agg(['count', 'sum', 'max']).reset_index()
    anual = anual[anual['count'] > min_count]
    max_lluvias_array = anual['max'].to_numpy()

    # Ajuste de distribuciones
    param_lognormal = stats.lognorm.fit(max_lluvias_array)
    param_gumbel = stats.gumbel_r.fit(max_lluvias_array)
    param_pearson3 = stats.pearson3.fit(max_lluvias_array)

    # Tests de bondad de ajuste
    ks_lognormal = stats.kstest(max_lluvias_array, 'lognorm', param_lognormal)[1]
    ks_gumbel = stats.kstest(max_lluvias_array, 'gumbel_r', param_gumbel)[1]
    ks_pearson3 = stats.kstest(max_lluvias_array, 'pearson3', param_pearson3)[1]

    lognormal_synth = stats.lognorm.rvs(*param_lognormal, size=1000)
    gumbel_synth = stats.gumbel_r.rvs(*param_gumbel, size=1000)
    pearson3_synth = stats.pearson3.rvs(*param_pearson3, size=1000)

    ad_lognormal = sm.stats.diagnostic.normal_ad(lognormal_synth)[0]
    ad_gumbel = sm.stats.diagnostic.normal_ad(gumbel_synth)[0]
    ad_pearson3 = sm.stats.diagnostic.normal_ad(pearson3_synth)[0]

    # Cálculo de periodos de retorno
    from scipy.stats import lognorm, gumbel_r, pearson3
    df_result = pd.DataFrame({'Periodo de Retorno (años)': periodos_retorno})
    df_result['Log-normal'] = [round(lognorm.ppf(1 - 1/t, *param_lognormal), 2) for t in periodos_retorno]
    df_result['Gumbel'] = [round(gumbel_r.ppf(1 - 1/t, *param_gumbel), 2) for t in periodos_retorno]
    df_result['Log-Pearson Tipo III'] = [round(pearson3.ppf(1 - 1/t, *param_pearson3), 2) for t in periodos_retorno]

    # Añadir resultados de los tests como filas
    df_result = format_results_table(
        df_result,
        ks=[ks_lognormal, ks_gumbel, ks_pearson3],
        ad=[ad_lognormal, ad_gumbel, ad_pearson3]
    )

    # Graficar
    if show_plot:
        plot_distributions(max_lluvias_array, param_lognormal, param_gumbel, param_pearson3)

    return df_result