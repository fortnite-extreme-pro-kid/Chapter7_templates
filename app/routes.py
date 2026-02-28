from app import app
from flask import render_template


@app.route('/')
@app.route('/index')
def index():
    """INDEX URL"""
    return render_template('index.html', title='Index page')



@app.route('/about-me')
def about_me():
    """ABOUT ME URL"""
    return render_template('about_me.html', title='ABOUT Me  page')