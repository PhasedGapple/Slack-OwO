import json
import time

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

with open("config.json", "r") as f:
    config = json.load(f)

app = App(token=config["slack-oauth"])

@app.message("owo ping") # listens for messages which include "owo ping"
def message_test(message, say):
    start = time.perf_counter()

    say("Pong!")

    latency = (time.perf_counter() - start) * 1000

    say(f"Latency: {latency:.2f}ms")


@app.event("message")
def event_msg(body, logger):
    pass

SocketModeHandler(app, config["slack-app-token"]).start()