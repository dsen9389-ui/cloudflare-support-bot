Cloudflare Support Bot

Overview
Manage customer support chats seamlessly inside group forums using serverless workers and aiogram 3.x.

Features
- Forward private chats to management topics
- Synchronize message edits and emoji replies
- Automatic spam filtering and user ban

Local Setup
1. Clone the repository.
2. Create a virtual environment and activate it.
3. Install dependencies: pip install -r requirements.txt
4. Copy .env.example to .env and fill in your bot token.
5. Run the bot: python main.py

Cloud Deployment
You can deploy this bot on Render or Koyeb for free by connecting your repository and setting the environment variable BOT_TOKEN.
