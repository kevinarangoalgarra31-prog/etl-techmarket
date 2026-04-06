import pandas as pd
from extract import extraer_mysql, extraer_excel


def transformar():
    df_mysql = extraer_mysql()
    df_excel = extraer_excel()

    # ==========================================
    # LIMPIEZA MYSQL
    # ==========================================
    df_mysql['fecha'] = pd.to_datetime(df_mysql['fecha'], dayfirst=True, errors='coerce')

    df_mysql['cliente'] = (
        df_mysql['cliente']
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .str.title()
    )

    correcciones_ciudad = {
        "bogota": "Bogotá",
        "bogotá": "Bogotá",
        "bogta": "Bogotá",
        "bogoota": "Bogotá",
        "medellin": "Medellín",
        "medellín": "Medellín",
        "cali": "Cali",
        "barranquilla": "Barranquilla",
        "barranqulla": "Barranquilla",
        "baranquilla": "Barranquilla",
    }

    df_mysql['ciudad'] = (
        df_mysql['ciudad']
        .str.lower()
        .str.replace(r"\s+", "", regex=True)
        .str.strip()
        .map(correcciones_ciudad)
    )

    df_mysql.dropna(inplace=True)
    df_mysql.drop_duplicates(inplace=True)

    df_mysql['valor_total'] = pd.to_numeric(df_mysql['valor_total'], errors='coerce')
    df_mysql = df_mysql[df_mysql['valor_total'] > 0]

    # ==========================================
    # LIMPIEZA EXCEL
    # ==========================================
    df_excel['nombre_producto'] = (
        df_excel['nombre_producto']
        .str.title()
        .str.replace("''", " ")
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
    )

    correcciones_categoria = {
        "electrodomesticos": "Electrodomésticos",
        "electrodoméstico": "Electrodomésticos",
        "electrodomestico": "Electrodomésticos",
        "tecnologia": "Tecnología",
        "tecnología": "Tecnología",
        "tecnlogia": "Tecnología",
        "tecnolgia": "Tecnología",
        "audio": "Audio",
        "aduio": "Audio",
        "accesorios": "Accesorios",
        "fotografia": "Fotografía",
        "wearables": "Wearables",
        "werables": "Wearables",
        "drones": "Drones",
        "droness": "Drones",
        "videojuegos": "Videojuegos",
        "video juegos": "Videojuegos",
        "redes": "Redes",
        "redess": "Redes",
        "oficina": "Oficina",
        "oficna": "Oficina"
    }

    df_excel['categoria'] = (
        df_excel['categoria']
        .str.lower()
        .str.strip()
        .str.replace(r"\s+", " ", regex=True)
        .map(correcciones_categoria)
        .str.title()
    )

    df_excel.dropna(inplace=True)
    df_excel.drop_duplicates(inplace=True)

    df_excel['precio_unitario'] = pd.to_numeric(df_excel['precio_unitario'], errors='coerce')
    df_excel = df_excel[df_excel['precio_unitario'] > 0]

    # ==========================================
    # MERGE + DERIVADOS
    # ==========================================
    df_merged = pd.merge(df_mysql, df_excel, how='inner', on='producto_id')

    df_merged['mes'] = pd.to_datetime(df_merged['fecha']).dt.month_name()
    df_merged['anio'] = pd.to_datetime(df_merged['fecha']).dt.year
    df_merged['ingreso_total'] = df_merged['cantidad'] * df_merged['valor_total']

    return df_merged


if __name__ == "__main__":
    df = transformar()
    print(df.head())