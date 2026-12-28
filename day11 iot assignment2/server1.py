from flask import Flask 
server=Flask(__name__)


@server.get('/')
def homepage():
    return "welcome this is a homepage...."
@server.get('/welcome')
def welcomepage():
    return "welcome to the sunbeam ...!!"
server.run()