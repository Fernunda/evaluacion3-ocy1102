
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.route('/')
def index():
    user_input = request.args.get('input', '')
    return f'<h1>{escape(user_input)}</h1>'

if __name__ == "__main__":
    app.run(host="0.0.0.0")
