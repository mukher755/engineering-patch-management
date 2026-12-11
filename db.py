import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

    config = {
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME")
    }

    # Cloud SQL connection
    if os.getenv("INSTANCE_CONNECTION_NAME"):
        config["unix_socket"] = (
            "/cloudsql/" + os.getenv("INSTANCE_CONNECTION_NAME")
        )

    # Local MySQL connection
    else:
        config["host"] = os.getenv("DB_HOST", "localhost")
        config["port"] = int(os.getenv("DB_PORT", "3306"))

    return mysql.connector.connect(**config)
