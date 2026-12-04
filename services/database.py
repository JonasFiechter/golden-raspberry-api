from sqlite3 import Cursor
from uuid import uuid4
import sqlite3
import threading
import csv
import os


class Client:
    """Simple client class that provides a basic and ready-to-scale structure 
    for Sqlite3.
    """
    
    client = sqlite3.connect(
        ":memory:",
        check_same_thread=False
    ) # Stores data in RAM and release thread protection

    _lock = threading.Lock()
    _initialized = False

    @classmethod
    def execute(cls, query: str, params: tuple = ()):
        with cls._lock:
            cursor = cls.client.cursor()

            try:
                cursor.execute(query, params)
                cls.client.commit()
                return cursor.fetchall()
            except Exception:
                cls.client.rollback()
                raise
            finally:
                cursor.close()

    @classmethod
    def load_csv(cls) -> list:
        """Returns a list of tuples containing the basic structure of the csv file adding
        a uuid4 random identifier as the first tuple index position"""
        csv_dir = os.environ.get("DATA_DIR", "dist")
        csv_path = csv_dir + "/" + os.environ.get("DATA_FILENAME", "movie_list.csv")

        movie_list = []

        with open(csv_path, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file, delimiter=os.environ.get("CSV_DELIMITER", ";"))
            for row in reader:
                year = row["year"]
                title = row["title"]
                studios = row["studios"]
                producers = row["producers"]
                winner = True if row.get("winner") else False

                movie_list.append(
                    (str(uuid4()), year, title, studios, producers, winner)
                )

        return movie_list

    @classmethod
    def initialize(
        cls,
    ) -> None:
        """Initialize the Database by creating a simple initial migration with the required
        table and populating it with the data from a .csv file.

        > Note: .csv files should be inside dist folder
        """
        if cls._initialized:
            return None
        
        cursor = cls.client.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS movie_list (
                id TEXT PRIMARY KEY,
                year INTEGER NOT NULL,
                title TEXT UNIQUE NOT NULL,
                studios TEXT NOT NULL,
                producers TEXT NOT NULL,
                winner BOOL
            )
        """
        )

        cls.client.commit()

        movies_list = cls.load_csv()

        cursor.executemany("""
                INSERT INTO movie_list (
                    id, 
                    year, 
                    title, 
                    studios, 
                    producers, 
                    winner
                ) VALUES (?, ?, ?, ?, ?, ?)
            """,
            movies_list
        )

        cls._initialized = True