from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def Home():
    return render_template("Home.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")

@app.route("/newBlogPost.html")
def newBlogPost():
    return render_template("newBlogPost.html")