# use Whoosh to access the previously created search index
from whoosh import index as whoosh_index

# use QueryParser to convert search terms into searchable queries
from whoosh.qparser import QueryParser

# Enable approximate matching for misspelled search terms
from whoosh.qparser import FuzzyTermPlugin

# open the existing Whoosh index without crawling the website again
ix = whoosh_index.open_dir("indexdir")

# verify that I can access the previously indexed webpages
# print("Available documents:", ix.doc_count())

# create a query parser to search the content field of my index
parser = QueryParser("content", schema=ix.schema)

# Add fuzzy search functionality to the query parser
parser.add_plugin(FuzzyTermPlugin())

# define a reusable function that accepts a search string
def search(query_text):
    query = parser.parse(query_text)

    # check how Whoosh interprets the search input
    print("Parsed query:", query)

    # create a list to store the matching webpages
    matching_pages = []


# convert a test search string into a Whoosh query
# query = parser.parse("books fantasy")

# check how Whoosh interprets the search input
# print("Parsed query:", query)

    # open a searcher to execute the query against the Whoosh index
    with ix.searcher() as searcher:
        results = searcher.search(query, limit=None)

        # display the number of matching documents
        print("Number of search results:", len(results))

        # iterate through the matching documents
        for result in results:
            #print("Title:", result["title"])
            #print("URL:", result["url"])
            #print()

            # store the info of each matching webpage
            matching_pages.append({
                "title": result["title"],
                "url": result["url"],
                "content": result["content"],

                ## Generate a relevant text excerpt based on the search query
                # "teaser": result.highlights("content")
            })

    # return the matching webpages for further processing
    return matching_pages

# test the reusable search function with different queries
# search("books fantasy")
# search("travel")

# only execute my search tests when running this file directly
if __name__ == "__main__":

    # test whether the search function returns the matching webpages
    test_results = search("books fantasy")
    print("Returned documents:", len(test_results))

    # test different search inputs
    print("Travel:", len(search("travel")))
    print("Unknown word:", len(search("haddedaddedudedamiauuwau")))
    print("Empty query:", len(search("")))
