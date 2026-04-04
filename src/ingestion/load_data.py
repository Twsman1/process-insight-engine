import pandas as pd

def load_csv(path):
    print(f"[INGESTION] Carregando dados de: {path}")
    
    df = pd.read_csv(path)
    
    print("[INGESTION] Dados carregados com sucesso")
    print(f"[INGESTION] Shape: {df.shape}")
    print(df.head())
    
    return df