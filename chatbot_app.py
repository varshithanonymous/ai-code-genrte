from flask import Flask, render_template, request, jsonify
from flask_socketio import SocketIO, emit, join_room
import google.generativeai as genai
import os
import re
import uuid
from datetime import datetime
import socket

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

API_KEY = "AIzaSyA0xN0TrPX2CfUint2t2rA-b19k6iHKZO4"
genai.configure(api_key=API_KEY)

conversation_state = {}
chat_history = {}

def generate_code(prompt, tech_stack):
    model = genai.GenerativeModel('gemini-2.5-flash')
    full_prompt = f"""
    Generate complete, production-ready code for: {prompt}
    Tech Stack: {tech_stack}
    
    Include ALL necessary files with frontend and backend logic.
    Format each file as:
    FILE: path/to/filename.ext
    ```language
    code here
    ```
    
    Include package.json, dependencies, and all required files.
    """
    response = model.generate_content(full_prompt)
    return response.text

def parse_files(generated_code):
    pattern = r'FILE:\s*([^\n]+)\s*```([^\n]*)\n(.*?)```'
    matches = re.findall(pattern, generated_code, re.DOTALL)
    files = []
    for file_path, lang, code in matches:
        files.append({
            'path': file_path.strip(),
            'language': lang.strip() or 'text',
            'code': code.strip()
        })
    return files

@app.route('/')
def index():
    return render_template('chat.html')

@app.route('/session/<session_id>')
def join_session(session_id):
    return render_template('chat.html', session_id=session_id)

@app.route('/create_session', methods=['POST'])
def create_session():
    session_id = str(uuid.uuid4())[:8]
    conversation_state[session_id] = {'stage': 'initial'}
    chat_history[session_id] = []
    return jsonify({'session_id': session_id})

@app.route('/get_history/<session_id>', methods=['GET'])
def get_history(session_id):
    if session_id in chat_history:
        return jsonify({'history': chat_history[session_id]})
    return jsonify({'history': []})

@socketio.on('join_session')
def handle_join(data):
    session_id = data['session_id']
    join_room(session_id)
    if session_id in chat_history:
        emit('load_history', {'history': chat_history[session_id]})

@socketio.on('send_message')
def handle_message(data):
    session_id = data['session_id']
    user_message = data['message'].strip()
    user_name = data['user_name']
    
    if session_id not in conversation_state:
        conversation_state[session_id] = {'stage': 'initial'}
    if session_id not in chat_history:
        chat_history[session_id] = []
    
    state = conversation_state[session_id]
    
    if user_message:
        user_msg = {
            'type': 'user',
            'message': user_message,
            'user_name': user_name,
            'timestamp': datetime.now().strftime('%H:%M')
        }
        chat_history[session_id].append(user_msg)
        socketio.emit('new_message', user_msg, room=session_id)
    
    response_data = None
    
    if state['stage'] == 'initial':
        state['stage'] = 'waiting_project'
        response_data = {
            'response': 'Hi! Ask me a project and I will develop it for you! What would you like me to build?',
            'type': 'text'
        }
    
    elif state['stage'] == 'waiting_project':
        state['project_description'] = user_message
        state['stage'] = 'waiting_tech_stack'
        response_data = {
            'response': f'Great! I\'ll develop "{user_message}" for you. Which tech stack would you like? (e.g., nextjs, react, python, vue)',
            'type': 'text'
        }
    
    elif state['stage'] == 'waiting_tech_stack':
        state['tech_stack'] = user_message
        state['stage'] = 'initial'
        
        try:
            generated_code = generate_code(state['project_description'], state['tech_stack'])
            files = parse_files(generated_code)
            
            response_data = {
                'response': f'Project generated successfully! Here are the files:',
                'type': 'files',
                'files': files,
                'project_name': state['project_description']
            }
        except Exception as e:
            state['stage'] = 'initial'
            response_data = {
                'response': f'Error: {str(e)}',
                'type': 'text'
            }
    
    if response_data:
        bot_msg = {
            'type': 'bot',
            'message': response_data['response'],
            'data': response_data,
            'timestamp': datetime.now().strftime('%H:%M')
        }
        chat_history[session_id].append(bot_msg)
        socketio.emit('new_message', bot_msg, room=session_id)

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

if __name__ == '__main__':
    local_ip = get_local_ip()
    print(f"\n" + "="*60)
    print(f"Server is running!")
    print(f"\nLocal access: http://127.0.0.1:5000")
    print(f"Network access: http://{local_ip}:5000")
    print(f"\nShare this link with others: http://{local_ip}:5000")
    print("="*60 + "\n")
    socketio.run(app, host='0.0.0.0', port=5000, debug=True, allow_unsafe_werkzeug=True)
