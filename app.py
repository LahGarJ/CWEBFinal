from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)
app.secret_key = 'top-secret'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///guestlist.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Blogpost(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    posttext = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

@app.route("/")
def Home():
    return render_template("Home.html")

@app.route("/blog")
def blog():
    newBlogPosts = Blogpost.query.all()
    return render_template("blog.html", newBlogPosts=newBlogPosts)

@app.route("/newBlogPost.html", methods={'GET', 'POST'})
def newBlogPost():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        posttext = request.form.get('posttext', '').strip()

        if not username or not posttext:
            error = "Please fill in all required fields"
            return render_template('newBlogPost.html', error=error)
        
        try:
            new_blogpost = Blogpost(
                username=username,
                posttext=posttext
            )
            db.session.add(new_blogpost)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            error = "An error occured while saving your post. Please try again."
            return render_template('newBlogPost.html', error=error)

        return render_template('postSuccess.html', username=username, posttext=posttext)   
    
    return render_template("newBlogPost.html")

