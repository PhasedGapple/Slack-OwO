import json
import time
import random
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

def generateSpongeBobChicken(text):
    text = "".join(
        char.lower() if i % 2 == 0 else char.upper()
        for i, char in enumerate(text)
    )
    
    file = Image.open("memes/spongebobchicken.png")
    img = ImageDraw.Draw(file)
    font = ImageFont.truetype("arial.ttf", 32)

    max_width = file.width - 16

    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test = current_line + (" " if current_line else "") + word

        if img.textbbox((0, 0), test, font=font)[2] <= max_width:
            current_line = test
        else:
            lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    x = 8

    img.text(
        (x, 50),
        "\n".join(lines),
        font=font,
        fill="black"
    )
    file.save("temp/chicken.png")


with open("config.json", "r") as f:
    config = json.load(f)

def load_cowoncy():
    with open("cowoncy.json", "r") as f:
        return json.load(f)
def save_cowoncy(data):
    with open("cowoncy.json", "w") as f:
        json.dump(data, f, indent=4)

def get_cowoncy(slack_id):
    data = load_cowoncy()
    return data.get(slack_id, {}).get("cowoncy", 0)
def add_cowoncy(slack_id, amount, last_daily=0):
    data = load_cowoncy()
    
    if slack_id not in data:
        data[slack_id] = {"cowoncy": 0, "last_daily": last_daily}
    data[slack_id]["cowoncy"] += amount
    if (last_daily == 0):
        save_cowoncy(data)
        return
    
    data[slack_id]["last_daily"] = last_daily
    save_cowoncy(data)


def msg(message, say, output):
    if "thread_ts" in message:
        sent = say(output, thread_ts=message["ts"])
    else:
        sent = say(output)  

    return sent

def regst(ok):
    return re.compile("^" + re.escape(ok), re.IGNORECASE)


app = App(token=config["slack-oauth"])

@app.message(regst("owo ping")) # listens for messages which include "owo ping"
def message_test(message, say, client):
    start = time.perf_counter()

    sent = msg(message, say, ":table_tennis_paddle_and_ball:| ...pong!")

    latency = (time.perf_counter() - start) * 1000
        
    client.chat_update(channel=message["channel"], ts=sent["ts"], text=f":table_tennis_paddle_and_ball:| ...pong! In {latency:.0f}ms")


@app.message(regst("owo coinflip"))
def message_test(message, say, client):
    slack_id = message["user"]
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    amntarg = message["text"].split()[2]
    gamble_amount = get_cowoncy(slack_id) if amntarg.lower() == "all" else int(amntarg)
    selection = "heads"
    if len(message["text"].split()) > 3 and message["text"].split()[3].startswith("tail"):
        selection = "tails"
    
    if get_cowoncy(slack_id) < gamble_amount:
        msg(message, say, "*🚫 | " + name + "*, You don't have enough cowoncy!")
        return

    start = time.perf_counter()

    sent = msg(message, say, f"*{name}* spent *:dollar:{gamble_amount}* and chose *{selection}*\nThe coin spins... :cheese-coin:")

    time.sleep(3)

    rd = random.randint(1, 3)

    winner = selection

    cfmsg = f"*{name}* spent *:dollar:{gamble_amount}* and chose *{selection}*\nThe coin spins... :coin: and you won :dollar:*{gamble_amount*2}*"

    if rd == 3:
        if selection == "heads":
            winner = "tails"
        else:
            winner = "heads"
        cfmsg = f"*{name}* spent *:dollar:{gamble_amount}* and chose *{selection}*\nThe coin spins... :coin: and you lost it all... :c"

        add_cowoncy(slack_id, -gamble_amount)
    else:
        add_cowoncy(slack_id, gamble_amount)

    
    client.chat_update(channel=message["channel"], ts=sent["ts"], text=cfmsg)

@app.message(regst("owo flip"))
def message_test(message, say, client):
    slack_id = message["user"]
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    amntarg = message["text"].split()[2]
    gamble_amount = get_cowoncy(slack_id) if amntarg.lower() == "all" else int(amntarg)
    selection = "heads"
    if len(message["text"].split()) > 3 and message["text"].split()[3].startswith("tail"):
        selection = "tails"
    
    if get_cowoncy(slack_id) < gamble_amount:
        msg(message, say, "*🚫 | " + name + "*, You don't have enough cowoncy!")
        return

    start = time.perf_counter()

    sent = msg(message, say, f"*{name}* spent *:dollar:{gamble_amount}* and chose *{selection}*\nThe coin spins... :cheese-coin:")

    time.sleep(3)

    rd = random.randint(1, 3)

    winner = selection

    cfmsg = f"*{name}* spent *:dollar:{gamble_amount}* and chose *{selection}*\nThe coin spins... :coin: and you won :dollar:*{gamble_amount*2}*"

    if rd == 3:
        if selection == "heads":
            winner = "tails"
        else:
            winner = "heads"
        cfmsg = f"*{name}* spent *:dollar:{gamble_amount}* and chose *{selection}*\nThe coin spins... :coin: and you lost it all... :c"

        add_cowoncy(slack_id, -gamble_amount)
    else:
        add_cowoncy(slack_id, gamble_amount)

    
    client.chat_update(channel=message["channel"], ts=sent["ts"], text=cfmsg)

@app.message(regst("owo choose"))
def message_pick(message, say, client):
    options = message["text"].split(maxsplit=2)[2].split("|")
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    if len(options) < 2:
        msg(message, say, "*🚫 | " + name + "*, you silly!  I can't just choose from one item!")
        return

    rd = random.randint(1, len(options))

    msgs = [f"I love *{options[rd-1]}*!", f"I like *{options[rd-1]}*!", f"definitely *{options[rd-1]}*!", f"*{options[rd-1]}* 100%"]

    msg(message, say, f"*🎲 | {name}*, {msgs[random.randint(1, len(msgs)) - 1]}")

@app.message(regst("owo pick"))
def message_pick(message, say, client):
    options = message["text"].split(maxsplit=2)[2].split("|")
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    if len(options) < 2:
        msg(message, say, "*🚫 | " + name + "*, you silly!  I can't just choose from one item!")
        return

    rd = random.randint(1, len(options))

    msgs = [f"I love *{options[rd-1]}*!", f"I like *{options[rd-1]}*!", f"definitely *{options[rd-1]}*!", f"*{options[rd-1]}* 100%"]
    
    msg(message, say, f"*🎲 | {name}*, {msgs[random.randint(1, len(msgs)) - 1]}")

@app.message(regst("owo decide"))
def message_pick(message, say, client):
    options = message["text"].split(maxsplit=2)[2].split("|")
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    if len(options) < 2:
        msg(message, say, "*🚫 | " + name + "*, you silly!  I can't just choose from one item!")
        return

    rd = random.randint(1, len(options))

    msgs = [f"I love *{options[rd-1]}*!", f"I like *{options[rd-1]}*!", f"definitely *{options[rd-1]}*!", f"*{options[rd-1]}* 100%"]
    
    msg(message, say, f"*🎲 | {name}*, {msgs[random.randint(1, len(msgs)) - 1]}")

@app.message(regst("owo cowoncy"))
def message_cow(message, say, client):
    slack_id = message["user"]
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    msg(message, say, ":dollar: *| " + name + "*, you currently have *" + str(get_cowoncy(slack_id)) + " cowoncy!*")

@app.message(regst("owo balance"))
def message_test(message, say, client):
    slack_id = message["user"]
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    msg(message, say, ":dollar: *| " + name + "*, you currently have *" + str(get_cowoncy(slack_id)) + " cowoncy!*")

@app.message(regst("owo daily"))
def message_test(message, say, client):
    slack_id = message["user"]
    data = load_cowoncy()
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")

    

    now = time.time()
    cooldown = 86400

    last_claim = data.get(slack_id, {}).get("last_daily", 0)

    if now - last_claim < cooldown:
        remaining = int(cooldown - (now - last_claim))
        hours = remaining // 3600
        minutes = (remaining % 3600) // 60

        msg(message, say, f"*⏱ |* Nu! *{name}*! You need to wait *{hours}H {minutes}M*")
        return

    msg(message, say, ":moneybag: *| " + name + "*, here is your daily :dollar: *605 cowoncy!*")
    add_cowoncy(slack_id, 605, now)

@app.message(regst("owo spongebobchicken"))
def message_sponge(message, say, client):
    generateSpongeBobChicken(message["text"].split(maxsplit=2)[2])
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    client.files_upload_v2(
        channel=message["channel"],
        file="temp/chicken.png",
        title="Spongebob Chicken",
        initial_comment=f"*🖼 | {name}* generated a meme!",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )
@app.message(regst("owo schicken"))
def message_sponge(message, say, client):
    generateSpongeBobChicken(message["text"].split(maxsplit=2)[2])
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    client.files_upload_v2(
        channel=message["channel"],
        file="temp/chicken.png",
        title="Spongebob Chicken",
        initial_comment=f"*🖼 | {name}* generated a meme!",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )

@app.event("message")
def event_msg(body, logger):
    pass

@app.event("app_mention")
def event_msg(body, logger):
    pass

@app.event("reaction_added")
def event_msg(body, logger):
    pass


SocketModeHandler(app, config["slack-app-token"]).start()