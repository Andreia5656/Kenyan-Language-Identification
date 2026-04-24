from __future__ import annotations

import csv
import os
from pathlib import Path

import mysql.connector
import pandas as pd
from dotenv import load_dotenv


ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT / ".env"
CSV_PATH = ROOT / "data" / "language_samples.csv"

load_dotenv(ENV_PATH)


def get_connection(database: str | None = None):
    target_database = database or os.getenv("MYSQL_DATABASE", "kenyan_language_identifier")
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=target_database,
    )


def create_database_and_tables() -> None:
    database_name = os.getenv("MYSQL_DATABASE", "kenyan_language_identifier")
    root_connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
    )
    root_cursor = root_connection.cursor()
    root_cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
    root_cursor.close()
    root_connection.close()

    connection = get_connection(database_name)
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS language_samples (
            id INT AUTO_INCREMENT PRIMARY KEY,
            text_sample VARCHAR(255) NOT NULL,
            language_label VARCHAR(50) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS prediction_logs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            input_text VARCHAR(255) NOT NULL,
            predicted_language VARCHAR(50) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    cursor.close()
    connection.close()


def seed_samples_from_csv() -> int:
    create_database_and_tables()
    with CSV_PATH.open(encoding="utf-8") as csv_file:
        rows = list(csv.DictReader(csv_file))

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM language_samples")
    existing_rows = cursor.fetchone()[0]
    if existing_rows > 0:
        cursor.close()
        connection.close()
        return existing_rows

    insert_query = """
        INSERT INTO language_samples (text_sample, language_label)
        VALUES (%s, %s)
    """
    insert_rows = [
        (row["text"].strip(), row["language"].strip())
        for row in rows
    ]
    cursor.executemany(insert_query, insert_rows)
    connection.commit()
    inserted_count = cursor.rowcount
    cursor.close()
    connection.close()
    return inserted_count


def load_samples_dataframe() -> pd.DataFrame:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("SELECT text_sample, language_label FROM language_samples")
    rows = cursor.fetchall()
    cursor.close()
    connection.close()
    return pd.DataFrame(rows, columns=["text", "language"])


def log_prediction(input_text: str, predicted_language: str) -> None:
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        """
        INSERT INTO prediction_logs (input_text, predicted_language)
        VALUES (%s, %s)
        """,
        (input_text.strip(), predicted_language.strip()),
    )
    connection.commit()
    cursor.close()
    connection.close()
