import requests
import json

def get_summary(book, chapter):
    base_url = 'https://openscriptureapi.org/api/scriptures/v1/lds/en/volume/bookofmormon/'
    # TODO: Create a URL string that will access the API for the given book and chapter
    # HINT: The URL should be in the format f"{base_url}{book.lower()}/{chapter}"
    url = f"{base_url}{book.lower()}/{chapter}"
    # HINT: Use the requests.get() method to access the API and return the JSON data
    response = requests.get(url)
    # HINT: Extract the summary from the JSON data and return it
    data = response.json()
    return data

def run_summary_tool():

    # Print a welcome message as shown in the example. "Welcome to the Book of Mormon Summary Tool!"
    print("Welcome to the book of Mormon Summary Tool")
    # Use a while loop to allow the user to input a book and chapter
    while True:

    # Ask the user for the book and chapter they would like to view a summary of
        book = input("Please enter the name of the book: ")
        chapter = input("Please enter the name of the chapter: ")
    # Use the get_summary() function to retrieve the summary and print it
    # If the book or chapter is invalid, catch the KeyError and print an error message
        try:
             summary = get_summary(book, chapter)
             print(summary)
        except KeyError:
            print("Invalid")

    # Ask the user if they would like to view another summary
    # If the user does not want to view another summary, print "Thank you for using Book of Mormon Summary Tool!"
    # do not forget to finish or break the loop


if __name__ == "__main__":
    run_summary_tool()