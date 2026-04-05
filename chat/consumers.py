import json
from channels.generic.websocket import WebsocketConsumer
from django.conf import settings
from groq import Groq

client = Groq(api_key=settings.GROQ_API_KEY)

class ChatConsumer(WebsocketConsumer):

    def connect(self):
        self.accept()
        self.send(text_data=json.dumps({
            "message": "🤖 AI Bot connected (LLaMA-3.1). Ask me anything!"
        }))

    def receive(self, text_data):
        data = json.loads(text_data)
        user_message = data.get("message")

        try:
            completion = client.chat.completions.create(
                model="llama-3.1-8b-instant",   # ✅ FIXED MODEL
                messages=[
                    {"role": "system", "content": "You are a helpful chatbot."},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7
            )

            ai_reply = completion.choices[0].message.content

        except Exception as e:
            print("GROQ ERROR:", e)
            ai_reply = "⚠️ AI service error. Please try again."

        self.send(text_data=json.dumps({
            "message": ai_reply
        }))
