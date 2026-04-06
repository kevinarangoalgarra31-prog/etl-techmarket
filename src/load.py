from transform import transformar
import os


def guardar_csv():
    df_merged = transformar()

    os.makedirs("data/processed", exist_ok=True)
    ruta = "data/processed/ventas_limpias.csv"

    df_merged.to_csv(ruta, index=False)

    print("\n ===== DATOS MERGED CON CAMPOS DERIVADOS ===== \n")
    print(df_merged)
    print("\nCSV creado con éxito en:", ruta)


if __name__ == "__main__":
    guardar_csv()