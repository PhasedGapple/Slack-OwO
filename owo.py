import json
import time

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

with open("config.json", "r") as f:
    config = json.load(f)

app = App(token=config["slack-oauth"])

@app.message("owo ping") # listens for messages which include "owo ping"
def message_test(message, say, client):
    start = time.perf_counter()

    sent = say(":table_tennis_paddle_and_ball:| ...pong!")

    latency = (time.perf_counter() - start) * 1000

    client.chat_update(channel=message["channel"], ts=sent["ts"], text=f":table_tennis_paddle_and_ball:| ...pong! In {latency:.2f}ms")


@app.event("message")
def event_msg(body, logger):
    pass

SocketModeHandler(app, config["slack-app-token"]).start()