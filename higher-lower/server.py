from flask import Flask
from random import randint
app = Flask(__name__)

r= randint(0,9)

@app.route('/')
def hello():
    return f'''<h1>Guess a number between 0 and 9</h1>
                <img src="https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExbWt2Z283djd2YnlpenN0Y2VwMW8wY2dvbWZlaWl0bGtmOHR0dm4yNiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/s5wFafpHxqKbIEERl9/giphy.gif"/>'''

@app.route('/<int:guess>')
def guessed(guess: int):
    if guess<r:
        return f'''
                <h2>Too low, try again</h2>
                <img src="https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExYWVkcjFwZjRtMjE4ajVvN2l1NXB5NWtpOGk5czE4a2Jka290OHppMCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/TCDJIu5KPJNybn6qW8/giphy.gif"/>'''

    elif guess>r:
        return f'''
                <h2>Too high, try again</h2>
                <img src="https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExNDJ6ZXM3MGtpYnZqc3pnanBnOG54Z2Q1YXVnZHdpdmFneHMwYms3aCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3oEdv719FUm1eomOAM/giphy.gif"/>'''

    else:
        return f'''
                <h2>Correct</h2>
                <img src="https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExZGZ4MnByYzY2MzUxeGM0czExNDZmb2c2enVqczJsdTBib2xmZTNvbSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/dQ2hNt4MVbguZ5yu4M/giphy.gif"/>'''

if __name__ == "__main__":
    app.run(debug=True)