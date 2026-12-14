# test_cryptohashkit.py
"""
Tests for CryptoHashKit module.
"""

import unittest
from cryptohashkit import CryptoHashKit

class TestCryptoHashKit(unittest.TestCase):
    """Test cases for CryptoHashKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoHashKit()
        self.assertIsInstance(instance, CryptoHashKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoHashKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
