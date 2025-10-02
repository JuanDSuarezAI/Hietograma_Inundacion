import pandas as pd
import numpy as np
from src.modeling import eventos_maximos

def test_eventos_maximos_output_shape():
    # Datos sintéticos
    df = pd.DataFrame({
        'NombreEstacion': ['A']*10 + ['B']*10,
        'año': list(range(2000, 2010))*2,
        'Valor': np.random.uniform(80, 200, 20)
    })
    result = eventos_maximos(df, estacion='A', min_count=0, periodos_retorno=[5, 10])
    # Debe tener 2 periodos + 2 filas de test = 4 filas
    assert result.shape[0] == 4
    # Debe tener las columnas correctas
    assert 'Log-normal' in result.columns
    assert 'Gumbel' in result.columns
    assert 'Log-Pearson Tipo III' in result.columns

def test_eventos_maximos_values():
    df = pd.DataFrame({
        'NombreEstacion': ['A']*10,
        'año': list(range(2000, 2010)),
        'Valor': np.linspace(100, 200, 10)
    })
    result = eventos_maximos(df, estacion='A', min_count=0, periodos_retorno=[5])
    # La primera fila debe ser el periodo de retorno
    assert result.iloc[0, 0] == 5
    # Las dos últimas filas deben ser los tests
    assert result.iloc[-2, 0] == 'Kolmogorov-Smirnov'
    assert result.iloc[-1, 0] == 'Anderson-Darling'