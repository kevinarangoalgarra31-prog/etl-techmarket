import pandas as pd
import mysql.connector

def extraer_mysql():
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",
        database="python"
    )

    consulta = "SELECT * FROM ventas"
    df_mysql = pd.read_sql(consulta, conexion)
    conexion.close()

    return df_mysql


def extraer_excel():
    df_excel = pd.read_excel("datos/productos_sucios.xlsx")
    return df_excel


if __name__ == "__main__":
    print(extraer_mysql().head())
    print(extraer_excel().head())