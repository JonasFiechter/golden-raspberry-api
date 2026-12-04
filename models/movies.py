from services.database import Client as DatabaseClient
from pydantic import BaseModel
from typing import List
from uuid import UUID


class Awards(BaseModel):
    id: UUID
    year: int
    title: str
    studio: str
    producer: str
    winner: bool


class AwardsInterval(BaseModel):
    producer: str
    interval: int
    previousWin: int
    followingWin: int


class AwardsMinMax(BaseModel):
    min: List[AwardsInterval]
    max: List[AwardsInterval]


class AwardsClient(DatabaseClient):
    def get_awards(self) -> List[Awards]:
        """Simply retrieves all awards available into the DB"""

        rows = self.execute("""
            SELECT 
                id, 
                year, 
                title, 
                studios,
                producers,
                winner
            FROM movie_list
        """
        )

        for row in rows:
            ...

        return rows