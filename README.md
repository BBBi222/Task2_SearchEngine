# Book Search Engine
Part of the seminar Artificial Intelligence and the Web, Task 2.
The aim of this project is to develop a search engine that automatically crawls a website, indexes its content and allows users to search for relevant information through a web interface.

After encountering several errors with the initially tested websites, I decided to build a book search engine using the website Books to Scrape (books.toscrape.com). This website contains 1,000 books and was specifically designed for practicing web scraping. 

## Technologies Used
- Python: Handles the application logic.
- Requests: Retrieves website content.
- BeautifulSoup: Parses HTML and extracts text and links.
- Whoosh: Handles indexing and searching.
- Flask: Connects the search function to the web interface.
- HTML: Defines the content and structure of the website.
- CSS: Defines the visual appearance of the website.
- Jinja2: Displays dynamic search results in HTML templates.

## Project Structure:
- crawler.py: Crawls the website and discovers internal links.
- search.py: Searches the persistent Whoosh index independently of the crawler.
- app.py: Connects the search function to the Flask web application.
- templates/home.html: Contains the homepage and search form.
- templates/results.html: Displays search results, clickable titles and text previews.
- indexdir/: Contains the automatically generated Whoosh index. This directory is created locally when running crawler.py
  and is excluded from GitHub.
- requirements.txt: Contains the required Python libraries.
- .gitignore: Excludes unnecessary local files from the Git repository.
- README.md: Explains the project, implementation and development process.

(will be still extended during development)

## Crawler Implementation
- started by retrieving a single website using the requests library. I initially tested several websites, including the CERN website and websites of Osnabrück University. However, I encountered certificate, connection and HTTP errors. I therefore decided to use Books to Scrape (books.toscrape.com) as my target website.

I implemented the crawler step by step:
- Retrieve the HTML content of the starting website.
- Parse the HTML using BeautifulSoup.
- Extract the page title and text.
- Correct the character encoding to UTF-8.
- Extract links from HTML anchor tags.
- Convert relative URLs into absolute URLs.
- Remove URL fragments to reduce unnecessary duplicate URLs.
- Filter links to remain within the selected website.
- Create an agenda for URLs that still need to be visited.
- Use a set to keep track of already visited URLs.
- Implement a while-loop to crawl multiple pages automatically.
- implemented a Boolean AND search function that accepts a list of search words and returns the URLs of webpages containing all of them.
- use Python set intersections to identify common URLs across multiple search terms. The search is case-insensitive and handles empty queries and unknown search words.
- tested the search function using an inverted index containing 771 distinct tokens extracted from ten catalogue pages.
- implemented exception handling after encountering a connection timeout during testing. This allows the crawler to continue if an individual HTTP request fails.

## Whoosh Integration
- extended my original dictionary-based inverted index by integrating the Whoosh library to provide persistent index storage.
- defined a schema containing three fields: URL, title and content. I use an index writer to add each successfully crawled webpage as an individual document.
- After the crawling process finishes, I commit the changes to store the index permanently in the indexdir directory.
- During my initial test, I successfully indexed ten webpages using Whoosh. I temporarily retained my original dictionary-based implementation to ensure that the existing functionality continued to work during the transition.

During development, I limited the crawler to ten pages to test its functionality. The initial automatic crawling test successfully retrieved ten pages with HTTP status code 200.

## Independent Search Program
- created a separate search.py file to search the persistent Whoosh index independently of the crawler.
- use Whoosh's QueryParser to interpret search queries and retrieve matching documents. The search function returns a list of dictionaries containing the URL, title and content of each matching webpage.
- successfully tested single-word queries, multiple-word queries, unknown search terms and empty queries.

## Flask Web Application
- created a basic web frontend using Flask, HTML and Jinja2.
- The homepage contains a search form that sends the user's query to the Flask application using a GET request.
- connected the Flask application to my independent Whoosh search function. The results page displays matching webpage titles, clickable links and short text previews. I also added a message for searches without matching results.

## Full Website Crawl
- removed the temporary ten-page crawling limit and deactivated my previous dictionary-based implementation because Whoosh now handles indexing and searching.
- deactivated my previous dictionary-based implementation because Whoosh now handles indexing and searching.
- successfully crawled and indexed 1,195 webpage documents from Books to Scrape.
- The generated index is stored permanently and can be accessed by the search application without crawling the website again.

## Creative Search Feature: Fuzzy Search
- extended the QueryParser with Whoosh's FuzzyTermPlugin.
- implemented fuzzy search to allow small spelling mistakes in search queries.
- Users can add ~1 to a search word to allow one character edit.
- added a short explanation on the homepage to show users how to use fuzzy search.
- successfully tested normal search queries and fuzzy search queries.

## Installation and Usage
- Install the required Python libraries: "python -m pip install -r requirements.txt"
- Run the crawler to create the Whoosh index: "python crawler.py"
- Start the Flask web application: "python -m flask --app app run"
- Open the following address in a web browser: "http://127.0.0.1:5000"
- Enter one or multiple search words to find matching webpages.

## UI Improvement
- created a static folder containing a style.css file.
- connected the CSS stylesheet to both HTML templates.
- added a consistent colour scheme with a cream background and dark green headings.
- styled the search field, button and clickable links.
- improved the readability through spacing and font settings.

The crawler does not need to be executed again for every search because the index is stored permanently.