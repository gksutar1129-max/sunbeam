from flask import Flask 
server= Flask(__name__)

@server.get('/')
def homepage():
    return "<html><body><h1> welcome to the homepage...!</html></body></h1>"

@server.get('/welcome')
def welcomepage():
    return "<htmp><body><h1>welcome to the sunbeam....!!</h1></body></html>"
server .run (host='0.0.0.0',port=5000)