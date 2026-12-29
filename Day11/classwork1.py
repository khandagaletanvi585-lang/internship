from flask import Flask
server=Flask(__name__)
@server.get('/')
def homepage():
    return "this is homepage........."
@server.get('/w')
def welcome():
    return "welcome to DKTE, Ichalkaranji"
server.run()