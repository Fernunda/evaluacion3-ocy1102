
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)

@app.after_request
def agregar_cabeceras_seguridad(response):
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['Permissions-Policy'] = 'geolocation=(), camera=(), microphone=()'
    response.headers['Cross-Origin-Opener-Policy'] = 'same-origin'
    response.headers['Cross-Origin-Embedder-Policy'] = 'require-corp'
    response.headers['Cross-Origin-Resource-Policy'] = 'same-origin'
    response.headers['Cache-Control'] = 'no-store'
    return response

@app.route('/')
def index():
    user_input = request.args.get('input', '')
    return f'<h1>{escape(user_input)}</h1>'

if __name__ == "__main__":
    app.run(host="0.0.0.0")
