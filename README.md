# AI Code Generator Chatbot

A Flask-based chatbot that generates complete project code using Google's Gemini AI.

## Features

- 🤖 AI-powered code generation
- 💻 Multiple tech stack support (React, Next.js, Python, Vue, etc.)
- 🔗 Shareable chat sessions
- 📁 Complete project file generation
- 🌐 Web-based interface

## Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set your Gemini API key:
```bash
export GEMINI_API_KEY=your_api_key_here
```

3. Run the app:
```bash
python chatbot_app.py
```

## Deployment

### Quick Deploy to Vercel

1. **Install Vercel CLI:**
```bash
npm i -g vercel
```

2. **Run the deployment script:**
```bash
deploy.bat
```

### Manual Deployment

1. **Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main
```

2. **Deploy to Vercel:**
```bash
vercel --prod
```

3. **Set Environment Variables:**
   - Go to your Vercel dashboard
   - Navigate to your project settings
   - Add `GEMINI_API_KEY` with your Google AI API key

## Environment Variables

- `GEMINI_API_KEY`: Your Google Generative AI API key

## Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML, CSS, JavaScript
- **AI:** Google Generative AI (Gemini)
- **Deployment:** Vercel

## Usage

1. Open the web app
2. Describe the project you want to build
3. Choose your preferred tech stack
4. Get complete, ready-to-use code files
5. Share your session with others using the share button

## API Endpoints

- `GET /` - Main chat interface
- `POST /create_session` - Create new chat session
- `POST /chat` - Send message and get AI response
- `GET /session/<id>` - Join existing session
- `GET /get_history/<id>` - Get chat history

## License

MIT License