from flask import Flask,render_template
from database import db_get_connetion
data=Flask(__name__)

@data.route('/')
def homepage():
    return "Home, welcome to the homepage"
@data.route('/home')
def home():
    return render_template('index.html')
@data.route('/about')
def about():
    return render_template("about.html")
if __name__=="__main__":
   data.run()