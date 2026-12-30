# Slack-Owo
A OwO Discord Bot Replica for Slack.
## Hosting it yourself
1. Create an Application in https://api.slack.com/apps
2. Grant it the following permissions:
- app_mentions:read
- channels:history
- channels:read
- chat:write
- groups:history
- im:history
- im:read
- mpim:history
- mpim:read
- reactions:read
3. Next, grant it the following event subscriptions:
- message.channels
- message.groups
- message.im
- message.mpim
- app_mention
- reaction_added
4. Then, install it to a workspace in the OAuth & Permissions tab.
5. You should see a OAuth key, enter it in config.json
## Disclaimer
This is not affiliated in any way with the official OwO Discord Bot.