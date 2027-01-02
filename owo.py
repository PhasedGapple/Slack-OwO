import json
import time
import random
import re
import textwrap

from PIL import Image, ImageDraw, ImageFont
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

pending_transactions = {}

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

def generateSlapCar(text):
    file = Image.open("memes/slapcar.png")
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
    file.save("temp/slapcar.png")

def generateisthisa(text):
    file = Image.open("memes/isthisa.png")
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
    
    bbox = img.multiline_textbbox((0, 0), "\n".join(lines), font=font, stroke_width=4)
    width = bbox[2] - bbox[0]

    img.multiline_text(
        ((file.width - width) / 2 - bbox[0], 515),
        "\n".join(lines),
        font=font,
        fill="white",
        stroke_width=4,
        stroke_fill="black"
    )
    file.save("temp/isthisa.png")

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
        sent = say(output, thread_ts=message["thread_ts"])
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
    generateSpongeBobChicken((message["text"].split(maxsplit=2) + ["", "", ""])[2])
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
    generateSpongeBobChicken((message["text"].split(maxsplit=2) + ["", "", ""])[2])
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    client.files_upload_v2(
        channel=message["channel"],
        file="temp/chicken.png",
        title="Spongebob Chicken",
        initial_comment=f"*🖼 | {name}* generated a meme!",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )

@app.message(regst("owo help"))
def message_help(message, say, client):
    msg(message, say, "*Command List*\n\nHeres a fun list of commands!\nFor more info on a specific command, `use owo help {command}`\nNeed more help? Come join our <https://hackclub.enterprise.slack.com/archives/C0D20TUQW80|guild>\n*💰 Economy*\n`cowoncy` `give` `daily`\n*🎱 Fun*\n`choose`\n*😂 Meme Generation*\n`spongebobchicken` `slapcar` `isthisa`\n*🤗 Actions*\n`cuddle` `hug`\n*🔧 Utility*\n`ping`")

@app.message(regst("owo give"))
def message_give(message, say, client):
    slack_id = message["user"]
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    amount = int(message["text"].split()[3])
    person = re.search(r"<@([A-Z0-9]+)>", message["text"].split()[2])
    if not person:
        msg(message, say, "*🚫 | " + name + "*, invalid arguments! >:c")
        return
    if person.group(1) == slack_id:
        msg(message, say, "*:credit_card: | <@" + slack_id + ">* sent *200 cowoncy* to... *<@" + slack_id + ">*... _but... why?_")
        return
    if get_cowoncy(slack_id) < amount:
            msg(message, say, "*🚫 | " + name + "*, You don't have enough cowoncy!")
            return
    personname = client.users_info(user=person.group(1))["user"]["profile"].get("display_name") or client.users_info(user=person.group(1))["user"]["profile"].get("name")
    transaction_id = str(time.time_ns())
    confirmationmsg = client.chat_postMessage(
    channel=message["channel"],
    thread_ts=message["thread_ts"] if message.get("thread_ts") else None,
    text=f"{name}, confirm your transaction",
    blocks=[
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": f"*{name}, you are about to give cowoncy to {personname}*\n\nTo confirm this transaction, click Confirm.\nTo cancel this transaction, click Cancel.\n\n_⚠️ It is against our rules to trade cowoncy for anything of monetary value. This includes real money, crypto, nitro, or anything similar. You will be banned for doing so._\n\n<@{slack_id}> will give <@{person.group(1)}>:\n```{amount} cowoncy```"
            }
        },
        {
            "type": "actions",
            "elements": [
                {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "✅ Confirm"},
                    "style": "primary",
                    "action_id": "confirm_transaction",
                    "value": transaction_id
                },
                {
                    "type": "button",
                    "text": {"type": "plain_text", "text": "❎ Cancel"},
                    "style": "danger",
                    "action_id": "cancel_transaction",
                    "value": transaction_id
                }
            ]
        }
    ]
)
    pending_transactions[transaction_id] = {
        "from": slack_id,
        "to": person.group(1),
        "amount": amount
    }

@app.message(regst("owo slapcar"))
def message_sponge(message, say, client):
    generateSlapCar((message["text"].split(maxsplit=2) + ["", "", ""])[2])
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    client.files_upload_v2(
        channel=message["channel"],
        file="temp/slapcar.png",
        title="Slap Car",
        initial_comment=f"*🖼 | {name}* generated a meme!",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )

@app.message(regst("owo slaproof"))
def message_sponge(message, say, client):
    generateSlapCar((message["text"].split(maxsplit=2) + ["", "", ""])[2])
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    client.files_upload_v2(
        channel=message["channel"],
        file="temp/slapcar.png",
        title="Slap Car",
        initial_comment=f"*🖼 | {name}* generated a meme!",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )

@app.message(regst("owo isthisa"))
def message_sponge(message, say, client):
    generateisthisa((message["text"].split(maxsplit=2) + ["", "", ""])[2])
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    client.files_upload_v2(
        channel=message["channel"],
        file="temp/isthisa.png",
        title="Is This A?",
        initial_comment=f"*🖼 | {name}* generated a meme!",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )

@app.message(regst("owo cuddle"))
def message_cuddle(message, say, client):
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    id = re.search(r"<@([A-Z0-9]+)>", message["text"].split()[2])
    name2 = client.users_info(user=id.group(1))["user"]["profile"]["display_name"]
    cuddlenum = random.randint(1, 12)
    cuddlefile = "action/cuddle" + str(cuddlenum) + ".gif"
    client.files_upload_v2(
        channel=message["channel"],
        file=cuddlefile,
        initial_comment=f"*{name} cuddles {name2}~ adorable!*",
        thread_ts=message["thread_ts"] if message.get("thread_ts") else None
    )

@app.message(regst("owo hug"))
def message_hug(message, say, client):
    name = client.users_info(user=message["user"])["user"]["profile"].get("display_name") or client.users_info(user=message["user"])["user"]["profile"].get("name")
    id = re.search(r"<@([A-Z0-9]+)>", message["text"].split()[2])
    name2 = client.users_info(user=id.group(1))["user"]["profile"]["display_name"]
    hugnum = random.randint(1, 12)
    hugfile = "action/hug" + str(hugnum) + ".gif"
    hugmsgs = [f"*{name} hugs {name2}!! Don't squeeze too hard!*", f"*{name} hugs {name2}!*", f"*{name} gives {name2} a big hug!*"]
    hugmsg = hugmsgs[random.randint(1, len(hugmsgs)) - 1]
    
    client.files_upload_v2(
        channel=message["channel"],
        file=hugfile,
        initial_comment=hugmsg,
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

@app.action("confirm_transaction")
def handle_confirm_transaction(ack, body, client):
    ack()
    transaction_ts = body["actions"][0]["value"]
    transaction = pending_transactions.get(transaction_ts)

    if not transaction:
        return

    from_user = transaction["from"]
    to_user = transaction["to"]
    amount = transaction["amount"]
    if body["user"]["id"] != transaction["from"]:
        return
    
    if get_cowoncy(from_user) < amount:
            client.chat_update(
                        channel=body["channel"]["id"],
                        ts=body["message"]["ts"],
                        text="*🚫 |  <@" + from_user + ">*, You don't have enough cowoncy!",
                        blocks=[]
                    )
    else:
        add_cowoncy(from_user, -amount)
        add_cowoncy(to_user, amount)
        
        client.chat_update(
            channel=body["channel"]["id"],
            ts=body["message"]["ts"],
            text=f":credit_card: *|* <@{from_user}> sent *{amount} cowoncy* to <@{to_user}>!",
            blocks=[]
        )

    del pending_transactions[transaction_ts]

@app.action("cancel_transaction")
def handle_cancel_transaction(ack, body, client):
    ack()

    transaction_id = body["actions"][0]["value"]
    transaction = pending_transactions.get(transaction_id)

    if not transaction:
        return

    if body["user"]["id"] != transaction["from"]:
        return

    del pending_transactions[transaction_id]

    client.chat_update(
        channel=body["channel"]["id"],
        ts=body["message"]["ts"],
        text="Transaction cancelled.",
        blocks=[]
    )

SocketModeHandler(app, config["slack-app-token"]).start()