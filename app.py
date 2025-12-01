from flask import Flask, request, jsonify, send_from_directory
from analyzer import analyze_password

app = Flask(__name__, static_url_path='', static_folder='.')

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.json
    password = data.get('password', '')
    result = analyze_password(password)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
