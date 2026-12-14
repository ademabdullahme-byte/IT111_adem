
from flask import Flask, render_template

# Create the Flask application
app = Flask(__name__)

# Homepage route
#When the route is called it calls the home function
@app.route("/")
def home():
    #means is searches and reads the html file and sends it back 
    return render_template("home.html")
#Looks in templates and finds "home.html"

# About page route here
@app.route("/about")
def about():
    return render_template("about.html")
#Contact page route here
@app.route("/contact")
def contact():
    return render_template("contact.html")
# Run the Flask application locally 
if __name__ == "__main__":
    app.run(debug=True)

