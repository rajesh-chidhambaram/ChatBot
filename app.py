from flask import Flask, render_template, request, jsonify, session
from chatbot.bot import ChatBot
from interview.mock import MockInterview
from feedback.weakness import update_weak_areas
import os

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key')

# Initialize modules
bot = ChatBot(data_folder=os.path.join(os.path.dirname(__file__), 'data'))
mock = MockInterview(data_folder=os.path.join(os.path.dirname(__file__), 'data'))


@app.route('/')
def index():
    """Serve chat UI."""
    # Ensure session storage for chat history and mock state
    session.setdefault('history', [])
    session.setdefault('mock_state', None)
    return render_template('index.html')


@app.route('/api/chat', methods=['POST'])
def chat():
    """Main chat endpoint for normal Q/A and guidance."""
    try:
        data = request.json or {}
        message = data.get('message', '').strip()
        if not message:
            return jsonify({'error': 'Empty message'}), 400

        # Append user message
        history = session.get('history', [])
        history.append({'from': 'user', 'text': message})

        # If currently in mock interview mode, route to mock handler
        mock_state = session.get('mock_state')
        # Validate mock_state has required keys
        if mock_state and isinstance(mock_state, dict) and 'sequence' in mock_state and 'index' in mock_state:
            # User answering a mock question
            res = mock.handle_answer(mock_state, message)
            # Update session mock_state and history
            session['mock_state'] = res.get('next_state')
            # Update weak area tracking based on analysis
            analysis = res.get('analysis') or {}
            qidx = mock_state.get('index', 0)
            sequence = mock_state.get('sequence', [])
            qtype = sequence[qidx].get('type') if qidx < len(sequence) else None
            weak_map = session.get('weak_areas', {})
            session['weak_areas'] = update_weak_areas(weak_map, analysis, qtype)
            bot_reply = res.get('reply')
            history.append({'from': 'bot', 'text': bot_reply})
            session['history'] = history
            return jsonify(res)
        elif mock_state:
            # Invalid mock state, reset it
            session['mock_state'] = None

        # Otherwise main bot reply
        reply = bot.get_reply(message)
        
        # Check if mock interview should start
        if reply == "__MOCK_START__":
            res = mock.start()
            session['mock_state'] = res.get('state')  # Store the actual state dict
            bot_reply = res.get('question')
            history.append({'from': 'bot', 'text': bot_reply})
            session['history'] = history
            return jsonify({'reply': bot_reply, 'mock_started': True})
        
        history.append({'from': 'bot', 'text': reply})
        session['history'] = history
        return jsonify({'reply': reply})
    
    except Exception as e:
        import traceback
        print(f"Error in /api/chat: {str(e)}")
        print(traceback.format_exc())
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/api/start_mock', methods=['POST'])
def start_mock():
    """Start a new mock interview session."""
    # Start new mock session (returns initial question state)
    state = mock.start()
    session['mock_state'] = state
    # Add to history
    history = session.get('history', [])
    history.append({'from': 'bot', 'text': state.get('question')})
    session['history'] = history
    return jsonify({'question': state.get('question'), 'state': state})


@app.route('/api/history', methods=['GET'])
def get_history():
    """Return chat history for frontend persistence."""
    return jsonify(session.get('history', []))


if __name__ == '__main__':
    app.run(debug=True)
