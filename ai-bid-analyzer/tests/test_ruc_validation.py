import unittest
from src.services.ruc_validation import validate_ruc

class TestRUCValidation(unittest.TestCase):

    def test_valid_ruc(self):
        # Assuming a valid RUC format and a mock response from the external service
        valid_ruc = "1234567890"
        response = validate_ruc(valid_ruc)
        self.assertTrue(response['valid'])
        self.assertEqual(response['message'], "RUC is valid.")

    def test_invalid_ruc(self):
        # Assuming an invalid RUC format and a mock response from the external service
        invalid_ruc = "0987654321"
        response = validate_ruc(invalid_ruc)
        self.assertFalse(response['valid'])
        self.assertEqual(response['message'], "RUC is invalid.")

    def test_empty_ruc(self):
        # Test with an empty RUC
        empty_ruc = ""
        response = validate_ruc(empty_ruc)
        self.assertFalse(response['valid'])
        self.assertEqual(response['message'], "RUC cannot be empty.")

if __name__ == '__main__':
    unittest.main()