"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
I used ChatGPT to understand unittest framework and
how to test individual function using different inputs.
For example, I take help with identifying test scenarios for
unique ID generation, invalid dates and missing required fields.
The unit tests were written,executed and verified by me.

Student Name: Sadia Afroze Zafrin
Student ID: 26032504
"""
import unittest

from src.core.item_manager import (
    generateItemID,
    validateItemType,
    validateRequiredFields,
    validateDate,
    createItem,
    registerItem,
    updateItem,
    updateItemStatus,
    deleteItem
)
class TestItemManager(unittest.TestCase):
    # sample items for testing
    def setUp(self):
        self.items = [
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
    # testing ID generation
    def test_generateItemID_lost(self):
        result = generateItemID("lost", [])
        self.assertEqual(result, "L001")
    def test_generateItemID_found(self):
        result = generateItemID("found", [])
        self.assertEqual(result, "F001")

    def test_generateItemID_existing(self):
        result = generateItemID("lost", self.items)
        self.assertEqual(result, "L002")

    def test_generateItemID_invalid(self):
        result = generateItemID("invalid", [])
        self.assertIsNone(result)
    # testing item type
    def test_validateItemType_valid(self):
        self.assertTrue(validateItemType("lost"))
        self.assertTrue(validateItemType("found"))

    def test_validateItemType_invalid(self):
        self.assertFalse(validateItemType("unknown"))

    # testing required fields
    def test_validateRequiredFields_valid(self):
        result = validateRequiredFields(
            "Wallet", "Accessories", "Brown",
            "Library", "Brown leather wallet"
        )
        self.assertTrue(result)

    def test_validateRequiredFields_empty(self):
        result = validateRequiredFields(
            "", "Accessories", "Brown",
            "Library", "Brown leather wallet"
        )
        self.assertFalse(result)

    def test_validateRequiredFields_spaces(self):
        result = validateRequiredFields(
            "   ", "Accessories", "Brown",
            "Library", "Brown leather wallet"
        )
        self.assertFalse(result)
    # testing date
    def test_validateDate_valid(self):
        self.assertTrue(validateDate("2026-11-26"))

    def test_validateDate_invalidFormat(self):
        self.assertFalse(validateDate("26-11-2026"))

    def test_validateDate_invalidDate(self):
        self.assertFalse(validateDate("2026-02-30"))
    def test_validateDate_empty(self):
        self.assertFalse(validateDate(""))

    # testing item creation
    def test_createItem(self):
        item = createItem(
            "found", "Phone", "Electronics",
            "Black", "Apple", "Library",
            "2026-11-26", "Black iPhone"
        )

        self.assertEqual(item["item_ID"], "F001")
        self.assertEqual(item["item_name"], "Phone")
        self.assertEqual(item["status"], "Found")
        self.assertIsNone(item["photo"])

    # testing item registration
    def test_registerItem_valid(self):
        item = registerItem(
            self.items, "found", "Phone",
            "Electronics", "Black", "Apple",
            "Library", "2026-11-26", "Black iPhone"
        )
        self.assertIsNotNone(item)
        self.assertEqual(len(self.items), 2)
        self.assertEqual(item["item_ID"], "F001")

    def test_registerItem_invalidType(self):
        item = registerItem(
            self.items, "unknown", "Phone",
            "Electronics", "Black", "Apple",
            "Library", "2026-11-26", "Black iPhone"
        )
        self.assertIsNone(item)
        self.assertEqual(len(self.items), 1)

    def test_registerItem_missingName(self):
        item = registerItem(
            self.items, "lost", "",
            "Electronics", "Black", "Apple",
            "Library", "2026-11-26", "Black iPhone"
        )
        self.assertIsNone(item)
        self.assertEqual(len(self.items), 1)
    def test_registerItem_invalidDate(self):
        item = registerItem(
            self.items, "lost", "Phone",
            "Electronics", "Black", "Apple",
            "Library", "invalid", "Black iPhone"
        )
        self.assertIsNone(item)
        self.assertEqual(len(self.items), 1)

    # testing item update
    def test_updateItem_valid(self):
        updateItem(self.items, "L001", "color", "Black")
        self.assertEqual(self.items[0]["color"], "Black")
    def test_updateItem_invalidID(self):
        result = updateItem(
            self.items, "L999", "color", "Black"
        )
        self.assertIsNone(result)
    def test_updateItem_invalidField(self):
        result = updateItem(
            self.items, "L001", "unknown", "Black"
        )
        self.assertIsNone(result)

    def test_updateItem_protectedField(self):
        result = updateItem(
            self.items, "L001", "item_ID", "L005"
        )

        self.assertIsNone(result)
        self.assertEqual(self.items[0]["item_ID"], "L001")

    # testing item status
    def test_updateItemStatus_matched(self):
        updateItemStatus(self.items, "L001", "Matched")
        self.assertEqual(self.items[0]["status"], "Matched")
    def test_updateItemStatus_returned(self):
        updateItemStatus(self.items, "L001", "Returned")
        self.assertEqual(self.items[0]["status"], "Returned")

    def test_updateItemStatus_invalid(self):
        result = updateItemStatus(
            self.items, "L001", "Unknown"
        )

        self.assertIsNone(result)
        self.assertEqual(self.items[0]["status"], "Lost")
    def test_updateItemStatus_invalidID(self):
        result = updateItemStatus(
            self.items, "L999", "Returned"
        )
        self.assertIsNone(result)

    # testing item deletion
    def test_deleteItem_valid(self):
        result = deleteItem(self.items, "L001")

        self.assertIsNotNone(result)
        self.assertEqual(len(self.items), 0)

    def test_deleteItem_invalidID(self):
        result = deleteItem(self.items, "L999")

        self.assertIsNone(result)
        self.assertEqual(len(self.items), 1)

    def test_deleteItem_empty(self):
        result = deleteItem([], "L001")
        self.assertIsNone(result)

if __name__ == "__main__":
    unittest.main()