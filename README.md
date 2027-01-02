# Slack-Owo
A OwO Discord Bot Replica for Slack.
## Hosting it yourself
1. Create an Application in https://api.slack.com/apps
2. Grant it the following permissions:
- app_mentions:read
- channels:history
- channels:read
- chat:write
- files:write
- groups:history
- im:history
- im:read
- mpim:history
- mpim:read
- reactions:read
- reactions:write
3. Next, grant it the following event subscriptions:
- message.channels
- message.groups
- message.im
- message.mpim
- app_mention
- reaction_added
4. Then, install it to a workspace in the OAuth & Permissions tab.
5. Clone the repository
6. You should see a OAuth key, enter it in config.json
7. Same thing for an app-level token in Basic Information, create one an enter it in config.json
8. Run ``pip install slack_bolt`` and ``pip install Pillow`` in the folder where the repository was cloned to.
9. Just run owo.py and it should work.
## Disclaimer
This is not affiliated in any way with the official OwO Discord Bot.