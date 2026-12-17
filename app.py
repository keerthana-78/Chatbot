from flask import Flask, request, jsonify
import ollama
import logging

app = Flask(__name__)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
            
        # Generate response using Ollama with Llama3.2
        response = ollama.generate(
            model='llama3.2',
            prompt=user_message,
            options={
                'temperature': 0.7,
                'max_tokens': 500
            }
        )
        
        # Extract the generated text
        bot_response = response.get('response', 'Sorry, I could not generate a response.')
        
        return jsonify({'response': bot_response})
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)