"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
In compliance with Keele University academic integrity policies,
I took help from ChatGPT to understand how json.dump() and
json.load() work so that I could save item details and contact
requests and access them again after closing the application.
I also took help to understand how FileNotFoundError and
JSONDecodeError can be handled so that the application does not
crash when the JSON file is missing or contains invalid data.
After learning these concepts, I worked on writing the storage
functions myself with help from AI explanations and suggestions.
I also used ChatGPT to review my code, find spelling mistakes
and correct errors during development.

Student Name: Sadia Afroze Zafrin
Student ID: 26032504
"""

import json
def saveItems(items):
    with open("data/items.json", "w")as file:
        json.dump(items, file, indent=4)


def loadItems():
    try:
        with open("data/items.json", "r") as file:
            items = json.load(file)
            return items
    except FileNotFoundError:
        print("Item file is not found. Starting with an empty list.")
        return[]
    except json.JSONDecodeError:
        print("Items file contains invalid json. starting with an empty list.")
        return[]


#save contact rqsts to the json file
def saveReq(requests):
    with open("data/requests.json", "w") as file:
        json.dump(requests, file, indent=4)


#load contact rqsts from json file
def loadReq():
    try:
        with open("data/requests.json", "r") as file:
            requests = json.load(file)
            return requests

    except FileNotFoundError:
        print("Request file is not found. Starting with an empty list.")
        return []

    except json.JSONDecodeError:
        print("Request file contains invalid json. Starting with an empty list.")
        return []
