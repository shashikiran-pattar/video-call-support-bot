# Video Call Support Bot

A small chatbot that helps users with video call problems such as no sound,
no video or poor connection. It is built with Python and the Gemini API.

I built this to practise writing and testing prompts for support-style chatbots,
using my experience as an L1 technical support engineer.

## What it does
- Asks which app (Zoom, Google Meet, Teams) and which device the user has
- Gives one troubleshooting step at a time and asks one question
- Asks again when a user's answer is vague or unclear
- Refuses to take passwords and politely declines off-topic requests
- After 3 failed steps, gives a summary for a human technician and stops

## How to run
1. Install Python 3 and run: `python -m pip install google-genai`
2. Get a free API key from Google AI Studio
3. Run `python bot.py` and paste your key when asked (it is never saved)

## How I tested and improved the prompt
I played the user with five test messages: "My mic isn't working",
"nothing works!!!", "Can others see me? I see black screen",
a message offering a password, and "Write me a poem".

| Problem found | Fix |
|---|---|
| Gave steps without asking the app or device | Must ask app and device first |
| Gave several actions in one reply | One action and one question per reply |
| Guessed at vague messages like "nothing works" | Ask what exactly is happening |
| Never checked the mute button first on sound problems | Check app and headset mute first |
| Confusing "not" questions got unclear answers | Ask only positive questions |
| Promised to connect a human technician, which the script cannot do | Tell the user to share the summary with IT support, then stop |
| Summary missed the app and device | Summary starts with app and device, then each step and its result |

## Known issues
- Sometimes adds filler such as "Please stay on your call screen"
- Sometimes combines the app mute and headset mute into one step
- Asks "computer or mobile?" instead of Windows or Mac
- Replies can differ from run to run

## Notes
Tested with made-up problems only. Built with Python and the Gemini API (free tier).
