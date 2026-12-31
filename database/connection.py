
import mysql.connector
from config import Config


def get_db_connection():
    """
    Membuat koneksi ke database MySQL Smart Vision Cafe.
    """
    try:
        connection = mysql.connector.connect(
            **Config.MYSQL_CONFIG
        )

        return connection

    except mysql.connector.Error as error:
        print(f"Koneksi database gagal: {error}")
        return None
