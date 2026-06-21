import sqlite3

from config.config_loader import load_config


def get_connection():
    config = load_config()

    conn = sqlite3.connect(
        config["database"]["path"]
    )

    conn.row_factory = sqlite3.Row

    return conn