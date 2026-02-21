from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/')
def hello():
    return jsonify({
        'message': 'Hello World!',
        'status': 'running',
        'demo': 'vulnerability-scanning-workflow'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

@app.route('/version')
def version():
    return jsonify({
        'python': '3.9.7',
        'flask': '2.0.1',
        'note': 'This version contains known vulnerabilities for demo purposes'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8079)