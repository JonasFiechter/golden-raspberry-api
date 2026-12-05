from flask import Flask
from services.database import Client as DatabaseClient
from models.movies import AwardsClient, AwardsMinMax, AwardInterval

# Flask standard instance
app = Flask(__name__)

# Initialize database
DatabaseClient.initialize()

@app.route("/producers/awards/intervals", methods=["GET"])
def award_intervals():
    """Route definition for awards winners intervals"""
    awards_client = AwardsClient()

    min_awards_interval:List[AwardInterval] = awards_client.min_interval_winners()
    max_awards_interval:List[AwardInterval] = awards_client.max_interval_winners()

    return AwardsMinMax(
        min=min_awards_interval,
        max=max_awards_interval
    ).model_dump_json(by_alias=True)
