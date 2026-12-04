from flask import Flask
from services.database import Client as DatabaseClient
from models.movies import AwardsClient


# Flask standard instance
app = Flask(__name__)

# Initialize database
DatabaseClient.initialize()

@app.route("/producers/awards/intervals", methods=["GET"])
def award_intervals():
    awards_client = AwardsClient()

    awards = awards_client.get_awards()
    return awards
