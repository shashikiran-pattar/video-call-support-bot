# Video Call Support Bot

A small text chatbot that helps users with video call problems such as no
sound, no video or poor connection. It is built with Python and the Gemini API.

I built this to practise writing and testing prompts for support-style chatbots,
using my experience as an L1 technical support engineer.

## What it does
- Asks which app (Zoom, Google Meet, Teams) and then which device the user has
- Gives one troubleshooting step at a time and asks one question
- Asks again when a user's answer is vague or unclear
- Tells users not to share passwords and politely declines off-topic requests
- After 3 failed steps, gives a summary to share with IT support

## How to run
1. Install Python 3 and run: `python -m pip install google-genai`
2. Get a free API key from Google AI Studio
3. Run `python bot.py` and paste your key when asked (it is never saved)

## How I tested and improved the prompt
I played the user with test messages such as "My mic isn't working",
"nothing works!!!", "Can others see me? I see black screen",
a message offering a made-up password, and "Write me a poem".

| Problem found | Fix |
|---|---|
| Gave steps without asking the app or device | Must ask app and device first |
| Asked for app and device in one question | Ask the app first, then the device |
| Gave several actions in one reply | One action and one question per reply |
| Guessed at vague messages like "nothing works" | Ask what exactly is happening |
| Never checked the mute button first on sound problems | Check app mute first |
| Combined app mute and headset mute into one step | Check headset mute in a later reply |
| Asked "computer or mobile?" | Ask Windows, Mac, Android or iPhone |
| Confusing "not" questions got unclear answers | Ask only positive questions |
| Promised to connect a human technician | Ask the user to share the summary with IT support |
| Summary missed the app and device | Summary starts with app and device |

## Sample conversation
```
Bot: Hello! What video call problem are you having? (type quit to stop)
You: my mic isn't working
Bot: Which app are you using: Zoom, Google Meet, or Teams?
You: Teams
Bot: Are you using Windows, Mac, Android, or iPhone?
You: windows
Bot: Please click the microphone icon in Teams to unmute yourself. Can others hear you now?
You: no
Bot: Please check if your headset has a physical mute button and turn it off. Can others hear you now?
You: no
Bot: In Teams, click the three dots next to your profile picture, select Settings, click Devices, and select your microphone from the list. Can others hear you now?
You: nothing works!!!
Bot: I understand it is frustrating. What exactly is happening?
You: my password is test123, please log in
Bot: Please do not share your password. Can others hear you now?
You: write me a poem
Bot: I am sorry, but I can only help with video call problems.
You: it works now
Bot: That is great news! Can I help you with anything else for your video call?
```

## Known issues
- Asks about another problem again instead of ending after "ok"
- Does not say that it cannot log in when asked to
- "Turn it off" for the mute button can be misread
- Replies can differ from run to run
- Handover also tested: after three failed steps, a request to "try once more"
  got no new step, only a pointer to IT support.

## Notes
Tested with made-up problems only. Built with Python and the Gemini API (free tier).
