"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
I used ChatGPT to understand how to test JSON file
reading and writing without affecting the original data.
For example, I took help with understanding temporary
directories, setUp() and tearDown(). 
The unit tests were written,executed and verified by me.

Student Name: Sadia Afroze Zafrin
Student ID: 26032504
"""

import unittest
import os
import json
import tempfile

from src.core.storage import (
    saveItems,
    loadItems,
    saveReq,
    loadReq
)

class TestStorage(unittest.TestCase):

    def setUp(self):

        # crting temporary folder for testing
        self.original_path =os.getcwd()

        self.temp_folder = tempfile.TemporaryDirectory()

        os.chdir(self.temp_folder.name)
        os.mkdir("data")

        # sample item data
        self.items=[
            {
                "item_ID": "L001",

                "item_type": "lost",
                "item_name": "Wallet",
                "category": "Accessories",
                "color": "Brown",
                "brand": "Gucci",
                "location": "Library",
                "date": "2026-11-26",
                "description": "Brown leather wallet",
                "photo": None,
                "status": "Lost"
            }
        ]

        # sample reqst data
        self.requests = [
            {
                "req_id": "R001",
                "item_ID": "L001",
                "requester_name": " Test User",
                "requester_contact": "test@example.com",
                "message": "I found your wallet",
                "status":"Pending",
                "response": ""
            }
        ]
    # remving temporary folder after testing
    def tearDown(self):

        os.chdir(self.original_path)
        self.temp_folder.cleanup()

    # testing saving items
    def test_saveItems_valid(self):
        saveItems(self.items)

        self.assertTrue(os.path.exists("data/items.json"))

        with open("data/items.json", "r") as file:
            result = json.load(file)

        self.assertEqual(result, self.items)

    def test_saveItems_empty(self):
        saveItems([])

        with open("data/items.json", "r") as file:
            result = json.load(file)

        self.assertEqual(result, [])

    def test_saveItems_overwrite(self):
        saveItems(self.items)

        self.items[0]["status"] = "Returned"
        saveItems(self.items)
        with open("data/items.json", "r") as file:
            result = json.load(file)

        self.assertEqual(result[0]["status"], "Returned")
        self.assertEqual(len(result), 1)

    # testing loading items
    def test_loadItems_valid(self):

        with open("data/items.json", "w") as file:

            json.dump(self.items, file)

        result = loadItems()

        self.assertEqual(result, self.items)

    def test_loadItems_empty(self):

        with open("data/items.json", "w") as file:
            json.dump([], file)

        result =loadItems()
        self.assertEqual(result, [])

    def test_loadItems_missingFile(self):
        result=loadItems()
        self.assertEqual(result, [])
    def test_loadItems_invalidJSON(self):

        with open("data/items.json", "w") as file:
            file.write("invalid json")

        result =loadItems()
        self.assertEqual(result, [])

    # testing saving requests
    def test_saveReq_valid(self):
        saveReq(self.requests)

        self.assertTrue(os.path.exists("data/requests.json"))

        with open("data/requests.json", "r") as file:
            result = json.load(file)

        self.assertEqual(result, self.requests)

    def test_saveReq_empty(self):
        saveReq([])

        with open("data/requests.json", "r") as file:
            result = json.load(file)
        self.assertEqual(result, [])
    def test_saveReq_overwrite(self):
        saveReq(self.requests)
        self.requests[0]["status"] = "Accepted"
        saveReq(self.requests)

        with open("data/requests.json", "r") as file:
            result = json.load(file)

        self.assertEqual(result[0]["status"], "Accepted")
        self.assertEqual(len(result), 1)
    # testing loading reqsts
    def test_loadReq_valid(self):

        with open("data/requests.json", "w") as file:
            json.dump(self.requests, file)

        result = loadReq()
        self.assertEqual(result, self.requests)

    def test_loadReq_empty(self):

        with open("data/requests.json", "w") as file:
            json.dump([], file)

        result = loadReq()
        self.assertEqual(result, [])

    def test_loadReq_missingFile(self):
        result = loadReq()
        self.assertEqual(result, [])

    def test_loadReq_invalidJSON(self):
        with open("data/requests.json", "w") as file:
            file.write("invalid json")

        result = loadReq()
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()