from ingestion.load_data import load_csv

def run_pipeline():
    print("[PIPELINE] Iniciando pipeline...\n")

    df = load_csv("data/raw/process_data.csv")

    print("\n[PIPELINE] Pipeline executado com sucesso!")

if __name__ == "__main__":
    run_pipeline()