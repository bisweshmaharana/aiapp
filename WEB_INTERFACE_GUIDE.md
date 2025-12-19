# 🌐 Web Interface - Quick Start

## ✅ Server is Running!

The web server is now running at:
**http://localhost:5000**

## 🚀 How to Use

1. **Open Browser**: Go to `http://localhost:5000`

2. **Click Microphone**: Click the 🎤 button

3. **Speak in Odia**: Say something like:
   - "ମୁଁ ସରକାରୀ ଯୋଜନା ଚାହୁଁଛି" (I want government scheme)

4. **See & Hear Response**: 
   - Your speech appears on the right (blue)
   - Agent response appears on the left (white)
   - Agent speaks the response

## 🎤 Voice Features

- **Input**: Browser's speech recognition (Odia)
- **Output**: Text-to-speech (Hindi/Odia)
- **Visual**: See entire conversation history

## 💬 Example Conversation

```
You: ମୁଁ ସରକାରୀ ଯୋଜନା ଚାହୁଁଛି
Agent: ଆପଣଙ୍କର ବୟସ କେତେ?

You: 68 ବର୍ଷ
Agent: ଆପଣଙ୍କର ବାର୍ଷିକ ଆୟ କେତେ?

You: 18000 ଟଙ୍କା
Agent: ଆପଣ କେଉଁଠାରେ ରୁହନ୍ତି?

You: ଓଡ଼ିଶା
Agent: [Shows eligible schemes]
```

## 🎯 What You See

- **Left side**: Agent responses (white bubbles)
- **Right side**: Your input (purple bubbles)
- **Microphone**: Red when listening
- **Loading**: Dots when processing

## 🔧 Technical Details

- **Frontend**: HTML/CSS/JavaScript with Web Speech API
- **Backend**: Flask server with agent logic
- **Port**: 5000
- **API**: POST /process for conversation

## 📝 Notes

- Works best in Chrome/Edge (Web Speech API support)
- Requires microphone permission
- Internet connection needed for speech recognition

---

**Enjoy the visual voice interface!** 🎉
