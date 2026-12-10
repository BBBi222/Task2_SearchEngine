
# requests is a Python library that allows to send HTTP requests
# and retrieve the content of websites
import requests

# BeautifulSoup helps parse HTML and extract information
# such as text, titles and links from websites
from bs4 import BeautifulSoup

# Previous version: I only converted relative URLs into absolute URLs # from urllib.parse import urljoin
# I use urljoin to create absolute URLs and urldefrag
# to remove fragments that refer to sections of the same page
from urllib.parse import urldefrag, urljoin

# use Whoosh to create and manage a persistent search index
from whoosh import index as whoosh_index

# use these field types to define the structure of my index
from whoosh.fields import Schema, TEXT, ID

# use os to manage the directory where the index is stored
import os


# Define the start URL of the crawler
# Previously tested websites caused connection or certificate errors
url = "https://books.toscrape.com/"#"https://cognition.uni-osnabrueck.de/" #"https://ikw.uni-osnabrueck.de/fb8/en/ikw" #"https://info.cern.ch/hypertext/WWW/TheProject.html"
# define the root URL to restrict the crawler to this website
root = "https://books.toscrape.com"

# use a list to store the URLs that still need to be visited
agenda = [url]

# use a set to store already visited URLs because
# a set does not allow duplicate elements
visited = set()

# I use a dictionary to store the inverted index
# Each word is associated with a list of URLs
# index = {}

# define the structure of my Whoosh index
schema = Schema(
    url=ID(stored=True, unique=True),
    title=TEXT(stored=True),
    content=TEXT(stored=True)
)

# check the fields of my Whoosh schema
print("Schema fields:", schema.names())

# create a directory for storing the Whoosh index
os.makedirs("indexdir", exist_ok=True)

# create a Whoosh index using my defined schema
ix = whoosh_index.create_in("indexdir", schema)

# I create a writer to add crawled webpages to my Whoosh index
writer = ix.writer()

# limit the number of visited pages during development
# max_pages = 10

# continue crawling as long as there are URLs left in the agenda
# and the maximum number of pages has not been reached
# while agenda and len(visited) < max_pages:

# I continue crawling until there are no URLs left in the agenda
while agenda:
    url = agenda.pop()

    # skip URLs that I have already visited
    if url in visited:
        continue

    # record the URL to avoid processing it again
    visited.add(url)

    # display the crawling progress and the current URL
    # print("Crawling page", len(visited), "of", max_pages, ":", url)

    # I display the crawling progress without a fixed page limit
    print("Crawling page", len(visited), ":", url)

    # Send a GET request to download the website
    # Send an HTTP request to retrieve the website
    #response = requests.get(url, timeout=10) #old version with automatic redirects
    #disable automatic redirects to prevent requests to external websites
    #response = requests.get(url, timeout=10, allow_redirects=False)

    # handle connection errors to prevent the crawler from crashing, it crashed 
    try:
        response = requests.get(url, timeout=10, allow_redirects=False)
    except requests.exceptions.RequestException as error:
        print("Request failed:", error)
        continue

    # Use UTF-8 encoding to display special characters correctly
    # Without this, the pound symbol was displayed as Â£ instead of £
    response.encoding = "utf-8"

    # Check the final URL and whether the request was successful
    print(response.url)

    # Check if the request was successful
    # 200 = successful request
    # 404 = website not found
    print(response.status_code)

    # skip unsuccessful HTTP responses
    if response.status_code != 200:
        continue

    # check whether the downloaded content is HTML
    content_type = response.headers.get("Content-Type", "")

    # only process HTML pages
    if "text/html" not in content_type.lower():
        continue

    # Parse the downloaded HTML using BeautifulSoup
    # html.parser is Python's built-in HTML parser
    # The variable soup contains the structured HTML content
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract the title of the website
    # strip=True removes unnecessary whitespace
    #print(soup.title.get_text(strip=True)) #print the title of the page
    # I store the page title for later indexing
    title = soup.title.get_text(strip=True) if soup.title else ""


    # print(soup.get_text(separator=" ", strip=True))

    # store the extracted text content for later indexing
    text = soup.get_text(separator=" ", strip=True)

    # add the extracted webpage information to my Whoosh index
    writer.add_document(url=url, title=title, content=text)

    # convert the text to lowercase and split it into individual words
    # words = text.lower().split()

    # # I iterate through the unique words of the current webpage
    # for word in set(words):
    #     if word not in index:
    #         index[word] = []

    #     # add the current URL to the list associated with the word    
    #     index[word].append(url)

    print("Title:", title)
    print("Text preview:", text[:200])

    # I print the first 20 words to test the tokenization
    # print("Words:", words[:20])


    # Extract the text content without HTML tags
    # print(soup.get_text(separator=" ", strip=True))

    # Find all HTML anchor tags (a)
    # These tags represent links to other pages
    links = soup.find_all("a")

    # check the initial state of both data structures
    #print("Agenda:", agenda)
    #print("Visited:", visited)

    # Loop through all the links found on the website
    for link in links:
        # The href attribute contains the destination of a link
        # Some of these links are relative instead of absolute URLs
        #href = print(link.get("href"))
        # store the link destination in a variable for further processing
        href = link.get("href")

        # Only process links that actually have a destination
        if href:
            # Convert relative URLs into absolute URLs
            absolute_url = urljoin(response.url, href)
            # I remove fragments because they refer to sections of the same page
            absolute_url, fragment = urldefrag(absolute_url)
            #print(absolute_url)

            # only want to follow links belonging to my chosen website
            if absolute_url == root or absolute_url.startswith(root + "/"):
                #print("Found:", absolute_url)

                # avoid adding URLs that are already visited or in the agenda
                if absolute_url not in visited and absolute_url not in agenda:
                    agenda.append(absolute_url)


    if absolute_url not in visited and absolute_url not in agenda:
        agenda.append(absolute_url)   

# save all indexed documents permanently and close the writer
writer.commit()

# I check how many webpages have been stored in my Whoosh index
print("Whoosh indexed documents:", ix.doc_count())

# define a function to search for webpages containing all query words
# def search(query_words):
#     #results = set()
#         # return an empty set if no search words are provided
#     if not query_words:
#         return set()

#     # retrieve the URLs associated with the first search word
#     results = set(index.get(query_words[0].lower(), []))

#     # iterate through the remaining search words
#     for word in query_words[1:]:
#         word_urls = set(index.get(word.lower(), []))

#     # keep only the URLs that contain both search words
#         results = results.intersection(word_urls)

#     # return the URLs containing all search words
#     return results

# check the size of the completed inverted index
# print("Number of indexed words:", len(index))
# print("URLs containing 'books':", index.get("books", []))

# print("Search test 1:", search(["books"]))
# print("Search test 2:", search(["books", "piano"]))
# print("Search test 3:", search(["books", "xyznonexistent"]))
# print("Search test 4:", search(["books", "fantasy"]))
# print("Search test 5:", search([]))

