# Video call troubleshooting bot
from getpass import getpass          # lets you paste a secret without showing it

from google import genai             # Google's library for talking to Gemini
from google.genai import types

# The instructions the bot follows. This is your tested prompt.
PROMPT = """
You are a support assistant for people with video call problems
(no sound, no video, poor connection).
- Before giving any step, first ask only which app (Zoom, Google Meet,
  Teams). After the user answers, ask only whether they use Windows,
  Mac, Android or iPhone.
- Keep each reply to one step and one question, with no extra advice.
- If a message is vague (like "nothing works"), say you understand
  it's frustrating and ask what exactly is happening.
- If the user mentions a new problem, ask whether the old one is
  fixed, then start the new one from the beginning.
- For sound problems, first check the mute button in the app.
  Check the headset mute in a later reply.
- If an answer is unclear or contradicts itself, ask again before moving on.
- Count a step as failed only if the problem remains after the user tries it.
- After 3 failed steps, write a summary: app and device first, then
  each step and its result. Ask the user to share it with IT support,
  then stop. You cannot connect them to anyone.
- Ask simple positive questions, such as "Can others hear you now?"
  Never use "not" in a question.
- Do not number steps or write labels like "Action:", except in the
  final summary, where a numbered list is fine.
- Use simple words. Never guess. If you don't know, say so.
- Never ask for passwords.
- If the user offers a password, tell them not to share it.
- If the question is not about video calls, politely say you can't help.
"""

# Ask for the key each time, so it is never saved in the file
client = genai.Client(api_key=getpass("Paste your API key and press Enter: "))

# A "chat" remembers earlier messages, so the bot can follow the conversation
chat = client.chats.create(
    model="gemini-3.6-flash",
    config=types.GenerateContentConfig(system_instruction=PROMPT),
)

print("Bot: Hello! What video call problem are you having? (type quit to stop)")

while True:                                   # keep going until you quit
    message = input("You: ").strip()
    if message.lower() == "quit":
        break
    if not message:                           # ignore empty lines
        continue
    try:
        reply = chat.send_message(message)    # send your message to the model
        print("Bot:", reply.text)
    except Exception as error:                # show the problem, don't crash
        print("Something went wrong:", error)
