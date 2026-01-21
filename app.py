import flask as Flask
import pickle

app = Flask.Flask(__name__)

@app.route('/')
def hello():
    return "Hello, World!"