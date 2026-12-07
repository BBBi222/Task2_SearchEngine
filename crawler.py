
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

# limit the number of visited pages during development
max_pages = 10

# continue crawling as long as there are URLs left in the agenda
# and the maximum number of pages has not been reached
while agenda and len(visited) < max_pages:
    url = agenda.pop()

    # skip URLs that I have already visited
    if url in visited:
        continue

    # record the URL to avoid processing it again
    visited.add(url)

    # display the crawling progress and the current URL
    print("Crawling page", len(visited), "of", max_pages, ":", url)

    # Send a GET request to download the website
    # Send an HTTP request to retrieve the website
    #response = requests.get(url, timeout=10) #old version with automatic redirects
    #disable automatic redirects to prevent requests to external websites
    response = requests.get(url, timeout=10, allow_redirects=False)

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

    print("Title:", title)
    print("Text preview:", text[:200])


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
        # I store the link destination in a variable for further processing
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


