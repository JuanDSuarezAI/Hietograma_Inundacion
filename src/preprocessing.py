import os
import pandas as pd
from zipfile import ZipFile

RAW_DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
PROCESSED_DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'processed')
OUTPUT_FILE = os.path.join(PROCESSED_DATA_DIR, 'historico_lluvias.parquet')
CSV_FILENAME = 'descargaDhime.csv'
COLUMNS_TO_KEEP = ['CodigoEstacion', 'NombreEstacion', 'Fecha', 'Valor']

def extract_and_concat_data(raw_dir):
    dfs = []
    for fname in os.listdir(raw_dir):
        if fname.lower().endswith('.zip'):
            zip_path = os.path.join(raw_dir, fname)
            with ZipFile(zip_path) as z:
                if CSV_FILENAME in z.namelist():
                    with z.open(CSV_FILENAME) as f:
                        df = pd.read_csv(f, header=0, sep=',', quotechar='"', encoding='utf-8')
                        df = df[COLUMNS_TO_KEEP]
                        dfs.append(df)
    if dfs:
        return pd.concat(dfs, ignore_index=True)
    else:
        return pd.DataFrame(columns=COLUMNS_TO_KEEP)

def run():
    os.makedirs(PROCESSED_DATA_DIR, exist_ok=True)
    df_all = extract_and_concat_data(RAW_DATA_DIR)
    df_all.to_parquet(OUTPUT_FILE, index=False)
    print(f'Datos procesados guardados en: {OUTPUT_FILE}')

def main():
    run()

if __name__ == '__main__':
    main()