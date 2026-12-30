import json

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

with open("config.json", "r") as f:
    config = json.load(f)

app = App(token=config["slack-oauth"])

SocketModeHandler(app, config["slack-app-token"]).start()