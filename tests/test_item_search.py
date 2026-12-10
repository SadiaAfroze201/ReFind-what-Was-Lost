"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
I used ChatGPT to understand different testing scenarios
for the item search functions. For example, I took help with
testing partial keywords, uppercase and lowercase inputs,
and searching with multiple criteria to understand how it works.
The unit tests were written, executed and verified by me.

Student Name: Sadia Afroze Zafrin
Student ID: 26032504
"""

import unittest

from src.core.item_search import (
    searchItemByID,
    searchItemByName,
    searchItemByCategory,
    searchItemByColor,
    searchItemByBrand,
    searchItemByLocation,
    searchItemByDate,
    searchItems
)
class TestItemSearch(unittest.TestCase):

    # sample items for testing
    def setUp(self):
        self.items = [
            {
                "item_ID": "L001",
                "item_type":"lost",
                "item_name": "Wallet",
                "category":"Accessories",
                "color": "Brown",
                "brand": "Gucci",
                "location": "Library",

                "date": "2026-11-26",
                "description": "Brown leather wallet",
                "photo": None,
                "status": "Lost"
            },
            {
                "item_ID": "F001",
                "item_type": 
                "found",
                "item_name":"Phone",
                "category": "Electronics",
                "color": "Black",
                "brand":"Apple",
                "location": "Campus",
                "date": "2026-11-27",
                "description":
                "Black iPhone",
                "photo": None,
                "status": "Found"
            },
            {
                "item_ID": "L002",
                "item_type": "lost",
                "item_name": "Bag",
                "category": "Accessories",
                "color": "Black",
                "brand": "",

                "location": "Library",
                "date": "2026-11-26",
                "description": "Black shoulder bag",
                "photo": None,
                "status": "Lost"
            }
        ]
    # testing srch by ID
    def test_searchItemByID_valid(self):
        result = searchItemByID(self.items, "L001")

        self.assertEqual(result, self.items[0])

    def test_searchItemByID_lowercase(self):
        result = searchItemByID(self.items, "l001")
        self.assertEqual(result, self.items[0])
    def test_searchItemByID_invalid(self):

        result = searchItemByID(self.items, "L999")
        self.assertIsNone(result)

    def test_searchItemByID_empty(self):
        result = searchItemByID(self.items, "")
        self.assertIsNone(result)

    # testing srch by name
    def test_searchItemByName_valid(self):
        result = searchItemByName(self.items, "Wallet")
        self.assertEqual(result, [self.items[0]])

    def test_searchItemByName_partial(self):
        result = searchItemByName(self.items, "Wall")
        self.assertEqual(result, [self.items[0]])
    def test_searchItemByName_uppercase(self):
        result = searchItemByName(self.items, "WALLET")

        self.assertEqual(result, [self.items[0]])

    def test_searchItemByName_spaces(self):
        result = searchItemByName(self.items, "  Wallet  ")
        self.assertEqual(result, [self.items[0]])

    def test_searchItemByName_notFound(self):
        result = searchItemByName(self.items, "Watch")
        self.assertEqual(result, [])

    def test_searchItemByName_empty(self):
        result = searchItemByName(self.items, "")
        self.assertEqual(result, [])

    # testing srch by category
    def test_searchItemByCategory_valid(self):
        result = searchItemByCategory(
            self.items, "Accessories"
        )
        self.assertEqual(
            result, [self.items[0], self.items[2]]
        )

    def test_searchItemByCategory_notFound(self):
        result = searchItemByCategory(self.items, "Clothing")
        self.assertEqual(result, [])
    # testing srch by color
    def test_searchItemByColor_valid(self):
        result = searchItemByColor(self.items, "Black")

        self.assertEqual(
            result, [self.items[1], self.items[2]]
        )

    def test_searchItemByColor_notFound(self):
        result = searchItemByColor(self.items, "Red")
        self.assertEqual(result, [])

    # testing srch by brand
    def test_searchItemByBrand_valid(self):
        result = searchItemByBrand(self.items, "Apple")

        self.assertEqual(result, [self.items[1]])

    def test_searchItemByBrand_notFound(self):
        result = searchItemByBrand(self.items, "Samsung")
        self.assertEqual(result, [])


    def test_searchItemByBrand_empty(self):
        result = searchItemByBrand(self.items, "")
        self.assertEqual(result, [])

    # testing srch by location
    def test_searchItemByLocation_valid(self):
        result = searchItemByLocation(self.items, "Library")

        self.assertEqual(
            result, [self.items[0], self.items[2]]
        )
    def test_searchItemByLocation_notFound(self):
        result =searchItemByLocation(self.items, "Airport")
        self.assertEqual(result, [])

    # testing srch by date
    def test_searchItemByDate_valid(self):
        result = searchItemByDate(self.items, "2026-11-26")

        self.assertEqual(
            result,[self.items[0], self.items[2]]
        )

    def test_searchItemByDate_notFound(self):
        result= searchItemByDate(self.items, "2026-12-01")
        self.assertEqual(result, [])

    # testing combined search
    def test_searchItems_singleCriteria(self):
        result=searchItems(self.items, color="Brown")
        self.assertEqual(result, [self.items[0]])

    def test_searchItems_multipleCriteria(self):
        result =searchItems(
            self.items,
            color="Black ",
            location="Library"
        )
        self.assertEqual(result, [self.items[2]])

    def test_searchItems_itemType(self):
        result =searchItems(self.items, item_type="lost")

        self.assertEqual(
            result, [self.items[0], self.items[2]]
        )

    def test_searchItems_partial(self):
        result = searchItems(
            self.items,
            item_name="Wall",

            location="Lib"
        )

        self.assertEqual(result, [self.items[0]])

    def test_searchItems_notFound(self):
        result = searchItems(
            self.items,
            item_name="Wallet",
            color="Red"
        )
        self.assertEqual(result, [])
    def test_searchItems_noCriteria(self):
        result = searchItems(self.items)
        self.assertEqual(result, self.items)
    def test_searchItems_emptyCriteria(self):
        result = searchItems(
            self.items,
            item_name="",
            color=""
        )

        self.assertEqual(result, self.items)

    def test_searchItems_emptyList(self):
        result = searchItems([], item_name="Wallet")
        self.assertEqual(result, [])

if __name__ == "__main__":
    unittest.main()