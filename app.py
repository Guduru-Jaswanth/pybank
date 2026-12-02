
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to PyBank</h1>
    <p>Your banking application is running!</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
