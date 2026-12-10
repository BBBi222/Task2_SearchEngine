# use Flask to create the web frontend of my search engine
from flask import Flask, render_template, request

# import my search function to retrieve matching webpages
from search import search

# initialize the Flask application
app = Flask(__name__)

# define the route for the homepage
@app.route("/") # Connects the homepage URL to the following function, it is called a decorator
def home(): # Defines the function executed when someone visits the homepage
    # return "Welcome to my Book Search Engine!" # 	Sends the response back to the browser
    return render_template("home.html")

# define the route for processing search queries
# Defines the URL for search requests
@app.route("/search") 
# Defines the function handling the request
def search_page():
    # Retrieves the search term from the URL, "": Default value if no query is provided
    query = request.args.get("q", "")
    # Temporarily displays the search term
    # return query

    # retrieve the matching webpages using my search function
    results = search(query)

    # temporarily display the number of matching webpages
    # return str(len(results))

    # pass the search results and query to my HTML template
    return render_template("results.html", results=results, query=query)