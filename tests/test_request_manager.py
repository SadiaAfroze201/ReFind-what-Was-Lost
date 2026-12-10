"""
GenAI Acknowledgment (Assessment 1 - Assisted Reviewer):
I used ChatGPT to understand how to test contact request
creation, status updates and replies. I also took help with
understanding unittest.mock and the patch() method to prevent
sample requests from being saved into the original JSON file
during testing.The unit tests were written,executed and verified 
by me.

Student Name: Sadia Afroze Zafrin
Student ID: 26032504
"""

import unittest
from unittest.mock import patch

from src.core.request_manager import (
    generateReqID,
    createreq,
    viewReq,
    updateReqStatus,
    replyToReq
)


class TestRequestManager(unittest.TestCase):

    # sample data for testing
    def setUp(self):
        self.items = [
            {
                "item_ID": "L001",
                "item_name": "Wallet",
                "item_type": "lost"

            },
            {
                "item_ID": "F001",
                "item_name": "Phone",
                "item_type": "found"
            }
        ]

        self.requests = [
            {
                "req_id": "R001",
                "item_ID": "L001",
                "requester_name": "Test User",

                "requester_contact": "test@example.com",
                "message": "I found your wallet",
                "status": "Pending",
                "response": ""
            }
        ]

        # preventing changes to original JSON file
        self.mock_save = patch(
            "src.core.request_manager.saveReq"
        )
        self.saveReq = self.mock_save.start()
        self.addCleanup(self.mock_save.stop)

    # testing reqst ID generation
    def test_generateReqID_empty(self):
        result = generateReqID([])

        self.assertEqual(result, "R001")

    def test_generateReqID_existing(self):
        result = generateReqID(self.requests)
        self.assertEqual(result, "R002")

    def test_generateReqID_highest(self):
        requests = [
            {"req_id": "R001"},
            {"req_id": "R005"},
            {"req_id": "R003"}
        ]

        result = generateReqID(requests)

        self.assertEqual(result, "R006")

    # testing contact reqst creation
    def test_createreq_valid(self):
        result = createreq(
            self.requests, self.items, "F001",
            "Test User", "test@example.com",
            "This is my phone"
        )

        self.assertIsNotNone(result)
        self.assertEqual(result["req_id"], "R002")
        self.assertEqual(result["item_ID"], "F001")
        self.assertEqual(result["status"], "Pending")
        self.assertEqual(result["response"], "")

        self.assertEqual(len(self.requests), 2)

        self.saveReq.assert_called_once_with(self.requests)

    def test_createreq_invalidID(self):
        result = createreq(
            self.requests, self.items, "L999",
            "Test User", "test@example.com",
            "I found your item"
        )

        self.assertIsNone(result)

        self.assertEqual(len(self.requests), 1)

    def test_createreq_emptyName(self):
        result = createreq(
            self.requests, self.items, "L001",
            "", "test@example.com",
            "I found your wallet"
        )

        self.assertIsNone(result)
        self.assertEqual(len(self.requests), 1)
    def test_createreq_emptyContact(self):
        result = createreq(
            self.requests, self.items, "L001",
            "Test User", "",

            "I found your wallet"
        )

        self.assertIsNone(result)
        self.assertEqual(len(self.requests), 1)

    def test_createreq_emptyMessage(self):
        result = createreq(

            self.requests, self.items, "L001",
            "Test User", "test@example.com", ""
        )
        self.assertIsNone(result)
        self.assertEqual(len(self.requests), 1)

    def test_createreq_spaces(self):
        result = createreq(
            self.requests, self.items, "L001",
            "Test User", "test@example.com", "   "
        )

        self.assertIsNone(result)
        self.assertEqual(len(self.requests), 1)

    # testing view reqsts
    def test_viewReq_valid(self):
        result = viewReq("L001", self.requests)
        self.assertEqual(result, [self.requests[0]])

    def test_viewReq_notFound(self):
        result = viewReq("F001", self.requests)
        self.assertEqual(result, [])

    def test_viewReq_empty(self):
        result = viewReq("L001", [])
        self.assertEqual(result, [])

    # testing reqst status update
    def test_updateReqStatus_accepted(self):
        result = updateReqStatus(
            self.requests, "R001", "Accepted"
        )

        self.assertTrue(result)
        self.assertEqual(
            self.requests[0]["status"], "Accepted"
        )

        self.saveReq.assert_called_once_with(self.requests)

    def test_updateReqStatus_rejected(self):

        result = updateReqStatus(
            self.requests, "R001", "Rejected"
        )

        self.assertTrue(result)
        self.assertEqual(
            self.requests[0]["status"], "Rejected"
        )

    def test_updateReqStatus_invalid(self):
        result = updateReqStatus(
            self.requests, "R001", "Unknown"
        )

        self.assertFalse(result)
        self.assertEqual(
            self.requests[0]["status"], "Pending"
        )

    def test_updateReqStatus_invalidID(self):
        result = updateReqStatus(
            self.requests, "R999", "Accepted"
        )

        self.assertFalse(result)
    # testing rply to reqsts
    def test_replyToReq_valid(self):
        result = replyToReq(
            self.requests, "R001",
            "Thank you for finding my wallet"
        )

        self.assertTrue(result)
        self.assertEqual(
            self.requests[0]["response"],
            "Thank you for finding my wallet"
        )

        self.saveReq.assert_called_once_with(self.requests)

    def test_replyToReq_empty(self):
        result = replyToReq(
            self.requests, "R001", ""
        )
        self.assertFalse(result)
        self.assertEqual(
            self.requests[0]["response"], ""
        )

    def test_replyToReq_spaces(self):
        result = replyToReq(
            self.requests, "R001", "   "
        )

        self.assertFalse(result)
    def test_replyToReq_invalidID(self):
        result = replyToReq(
            self.requests, "R999", "Thank you"
        )
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()