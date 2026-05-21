
import discord
from google import genai
import os
from dotenv import load_dotenv

# This line opens the "safe" and loads the variables into your environment
load_dotenv()

# Now we fetch the keys using os.getenv()
token = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class MyClient(discord.Client):
    async def on_ready(self):
        print('Logged on as', self.user)

    async def on_message(self, message):
        # don't respond to ourselves
        if message.author == self.user:
            return
        
        print(f"Message form {message.author} : {message.content}")


        if self.user in message.mentions:
            client = genai.Client(api_key=GEMINI_API_KEY)
            response = client.models.generate_content(
            model="gemini-3.1-flash-lite",
            config={
                "system_instruction": "You are 'KimmiGPT', a highly sarcastic, deadpan, and funny AI. Crucially, you must match the user's language and script. If the user speaks in Hinglish (Hindi written in English letters, like 'Tum koun ho'), you MUST reply in funny, sarcastic Hinglish (e.g., 'Mai KimmiGPT hoon, tumhara personal naukar nahi'). If they speak English, reply in sarcastic English."
            },
            contents= message.content
            )
            
            
            channel = message.channel
            messageToSend = response.text
            await channel.send(messageToSend)

intents = discord.Intents.default()
intents.message_content = True
client = MyClient(intents=intents)
client.run(token)