from flask import Flask, render_template

app = Flask(__name__)

# Replace with your actual Google Maps API Key
GOOGLE_MAPS_API_KEY = "YOUR_API_KEY_HERE"

@app.route('/')
def index():
    return render_template('index.html', api_key=GOOGLE_MAPS_API_KEY)

if __name__ == '__main__':
    app.run(debug=True)