from services.database import Client as DatabaseClient
from pydantic import BaseModel, ConfigDict
from typing import List
from uuid import UUID
from copy import deepcopy
from pydantic.alias_generators import to_camel
import re


class Award(BaseModel):
    id: UUID
    year: int
    title: str
    studios: List[str]
    producers: List[str]
    winner: bool


class AwardInterval(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)
    producer: str
    interval: int
    previous_win: int
    following_win: int


class AwardsIntervalSig(AwardInterval):
    combined_signatures: list = []


class AwardsMinMax(BaseModel):
    min: List[AwardInterval]
    max: List[AwardInterval]


class AwardsClient(DatabaseClient):
    def __init__(self):
        self.awards: List[Award] = self.get_awards()

    def get_awards(self) -> List[Award]:
        """Simply retrieves all awards available into the DB"""

        rows = self.execute("""
            SELECT 
                id, 
                year, 
                title, 
                studios,
                producers,
                winner
            FROM movie_list WHERE winner=true
            ORDER BY year DESC
        """
        )

        awards = [
            Award(
                id=row[0],
                year=row[1],
                title=row[2],
                studios=row[3].split(","),
                producers=re.split(r"\s*,\s*|\s+and\s+", row[4]), # Some producers use sep as "and"
                winner=row[5]
            ) for row in rows
        ]

        return awards

    def find_intervals(self) -> dict:
        producers_intervals = {}

        # We got a ordered list by year and we have unique IDs than let's mirror it and compare
        for l_award in self.awards:

            # For each producer we iterate over the list again to find repeated occurances
            for producer in l_award.producers:

                for r_award in self.awards:

                    # Check if current producer have another award
                    if producer in r_award.producers:
                    
                        # To use producer as key we need to parse the str
                        producer_key = producer.replace(" ", "_").lower()

                        if l_award.id == r_award.id:
                            continue

                        award_interval = AwardsIntervalSig(
                            producer=producer,
                            interval=l_award.year - r_award.year,
                            previous_win=r_award.year,
                            following_win=l_award.year,
                            combined_signatures=[l_award.id, r_award.id]
                        )
                        
                        # Time to build the response adding the interval to the dict
                        if isinstance(producers_intervals.get(producer_key), list):
                            verified_interval = False

                            # Verify if already have a comparison between same awards
                            for interval in producers_intervals.get(producer_key):
                                if (
                                    l_award.id in interval.combined_signatures and
                                    r_award.id in interval.combined_signatures
                                ):
                                    verified_interval = True

                            if not verified_interval:
                                producers_intervals[producer_key].append(award_interval)

                        else:
                            producers_intervals[producer_key] = [award_interval]        

        return producers_intervals

    def min_interval_winners(self) -> List[AwardInterval]:
        """Iterate awards_list and returns the winners with the smaller interval
        between two wins in a row"""

        intervals = self.find_intervals()

        lowest_intervals: List[AwardInterval] = []
        lowest = None

        for key, intervals in intervals.items():
            for interval in intervals:
                
                # Compare with lowest value
                if not lowest or interval.interval < lowest:
                    lowest = interval.interval
                    lowest_intervals.clear()
                    lowest_intervals.append(interval)

                elif interval.interval == lowest:
                    lowest_intervals.append(interval)


        return lowest_intervals

    def max_interval_winners(self) -> List[AwardInterval]:
        """Iterate awards_list and returns the winners with the bigger interval
        between two wins in a row"""
        intervals = self.find_intervals()
        filtered_intervals = {}

        highest_intervals: List[AwardInterval] = []
        highest = None

        # Filter non consecutive awards
        # Check if between previous and following we have other values, if so we discard
        for key, p_intervals in intervals.items():
            for i, interval in enumerate(p_intervals):
                previous, following = interval.previous_win, interval.following_win
                consecutive = True

                for j in range(len(p_intervals)):
                    if i == j:
                        continue

                    if (
                        p_intervals[j].previous_win >= previous and 
                        p_intervals[j].following_win <= following
                    ):
                        consecutive = False

                if consecutive:
                    if not isinstance(filtered_intervals.get(key), list):
                        filtered_intervals[key] = [interval]
                    else:
                        filtered_intervals[key].append(interval)

        intervals = filtered_intervals

        for key, intervals in intervals.items():
            for interval in intervals:
                
                # Compare with highest value
                if not highest or interval.interval > highest:
                    highest = interval.interval
                    highest_intervals.clear()
                    highest_intervals.append(interval)

                elif interval.interval == highest:
                    highest_intervals.append(interval)


        return highest_intervals

