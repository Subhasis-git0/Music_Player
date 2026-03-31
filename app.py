from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Search API route
@app.route('/search')
def search():
    query = request.args.get('q')

    if not query:
        return jsonify([])

    url = f"https://itunes.apple.com/search?term={query}&entity=song&limit=10"
    
    try:
        response = requests.get(url)
        data = response.json()
        return jsonify(data.get('results', []))
    except:
        return jsonify([])

if __name__ == '__main__':
    app.run(debug=True)