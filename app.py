import webview
from flask import Flask, render_template, request, jsonify
import threading
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/search')
def search():
    query = request.args.get('q')

    url = f"https://itunes.apple.com/search?term={query}&entity=song&limit=10"
    response = requests.get(url)
    data = response.json()

    return jsonify(data.get('results', []))


def start_flask():
    app.run(debug=False, port=5000)


if __name__ == '__main__':
    # Run Flask in background
    threading.Thread(target=start_flask).start()

    # Open desktop window
    webview.create_window("Music Player 🎵", "http://127.0.0.1:5000", width=350, height=500)
    webview.start()