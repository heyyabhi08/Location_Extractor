"""
Unit tests for the LocationExtractor class.
"""

import unittest
from unittest.mock import Mock, patch
from location_extractor import LocationExtractor


class TestLocationExtractor(unittest.TestCase):
    """Test cases for LocationExtractor class."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures that are reused across tests."""
        try:
            cls.extractor = LocationExtractor()
        except OSError:
            cls.skipTest(cls, "SpaCy model not installed")
    
    def test_initialization_valid_model(self):
        """Test successful initialization with valid model."""
        extractor = LocationExtractor("en_core_web_sm")
        self.assertIsNotNone(extractor.nlp)
    
    def test_initialization_invalid_model(self):
        """Test initialization with invalid model raises OSError."""
        with self.assertRaises(OSError):
            LocationExtractor("invalid_model_name")
    
    def test_extract_locations_basic(self):
        """Test basic location extraction."""
        text = "List properties in Mumbai and Delhi"
        locations = self.extractor.extract_locations(text)
        
        self.assertIsInstance(locations, list)
        self.assertTrue(len(locations) >= 1)
        self.assertTrue(any(loc in ["Mumbai", "Delhi"] for loc in locations))
    
    def test_extract_locations_multiple(self):
        """Test extraction of multiple locations."""
        text = "I want to visit Paris, London, and Tokyo next year"
        locations = self.extractor.extract_locations(text)
        
        self.assertIsInstance(locations, list)
        expected_locations = ["Paris", "London", "Tokyo"]
        
        # At least some locations should be extracted
        found_locations = [loc for loc in locations if loc in expected_locations]
        self.assertTrue(len(found_locations) >= 2)
    
    def test_extract_locations_empty_string(self):
        """Test extraction from empty string."""
        locations = self.extractor.extract_locations("")
        self.assertEqual(locations, [])
    
    def test_extract_locations_none_input(self):
        """Test extraction from None input."""
        locations = self.extractor.extract_locations(None)
        self.assertEqual(locations, [])
    
    def test_extract_locations_no_locations(self):
        """Test extraction from text with no locations."""
        text = "I love programming and artificial intelligence"
        locations = self.extractor.extract_locations(text)
        self.assertEqual(locations, [])
    
    def test_extract_locations_duplicates(self):
        """Test that duplicate locations are removed."""
        text = "Travel from Mumbai to Mumbai via Mumbai"
        locations = self.extractor.extract_locations(text)
        
        # Check that Mumbai appears only once
        mumbai_count = locations.count("Mumbai")
        self.assertEqual(mumbai_count, 1)
    
    def test_extract_locations_with_details(self):
        """Test detailed location extraction."""
        text = "Properties in Pune and Mumbai"
        locations = self.extractor.extract_locations_with_details(text)
        
        self.assertIsInstance(locations, list)
        if locations:
            self.assertIn("text", locations[0])
            self.assertIn("label", locations[0])
            self.assertIn("start", locations[0])
            self.assertIn("end", locations[0])
    
    def test_extract_locations_with_details_empty(self):
        """Test detailed extraction from empty string."""
        locations = self.extractor.extract_locations_with_details("")
        self.assertEqual(locations, [])
    
    def test_get_unique_locations(self):
        """Test unique location extraction returns a set."""
        text = "Visit Delhi, Mumbai, and Delhi again"
        locations = self.extractor.get_unique_locations(text)
        
        self.assertIsInstance(locations, set)
        if locations:
            self.assertTrue(len(locations) >= 1)
    
    def test_indian_cities(self):
        """Test extraction of Indian city names."""
        text = "Find apartments in Mumbai, Delhi, Bangalore, and Chennai"
        locations = self.extractor.extract_locations(text)
        
        # At least some locations should be found
        self.assertTrue(len(locations) >= 2)
    
    def test_mixed_entities(self):
        """Test that only location entities are extracted."""
        text = "John went to New York and met Sarah at the Empire State Building"
        locations = self.extractor.extract_locations(text)
        
        # Should extract New York but not person names
        location_texts = [loc for loc in locations]
        
        # New York should be in locations
        self.assertTrue(any("New York" in loc or "York" in loc for loc in location_texts))
        
        # Person names should not be in locations
        self.assertNotIn("John", location_texts)
        self.assertNotIn("Sarah", location_texts)


class TestLocationExtractorMocked(unittest.TestCase):
    """Test cases using mocked SpaCy components."""
    
    @patch('location_extractor.spacy.load')
    def test_extract_with_mocked_nlp(self, mock_load):
        """Test extraction with mocked SpaCy NLP."""
        # Create mock entities
        mock_ent1 = Mock()
        mock_ent1.text = "London"
        mock_ent1.label_ = "GPE"
        
        mock_ent2 = Mock()
        mock_ent2.text = "Amazon"
        mock_ent2.label_ = "ORG"
        
        # Create mock doc
        mock_doc = Mock()
        mock_doc.ents = [mock_ent1, mock_ent2]
        
        # Create mock nlp
        mock_nlp = Mock()
        mock_nlp.return_value = mock_doc
        mock_load.return_value = mock_nlp
        
        # Test
        extractor = LocationExtractor()
        locations = extractor.extract_locations("Some text")
        
        # Should only extract GPE/LOC entities
        self.assertEqual(locations, ["London"])
    
    @patch('location_extractor.spacy.load')
    def test_extract_details_with_mock(self, mock_load):
        """Test detailed extraction with mocked SpaCy."""
        # Create mock entity
        mock_ent = Mock()
        mock_ent.text = "Paris"
        mock_ent.label_ = "GPE"
        mock_ent.start_char = 10
        mock_ent.end_char = 15
        
        # Setup mock
        mock_doc = Mock()
        mock_doc.ents = [mock_ent]
        
        mock_nlp = Mock()
        mock_nlp.return_value = mock_doc
        mock_load.return_value = mock_nlp
        
        # Test
        extractor = LocationExtractor()
        locations = extractor.extract_locations_with_details("Some text")
        
        expected = [{
            "text": "Paris",
            "label": "GPE",
            "start": 10,
            "end": 15
        }]
        
        self.assertEqual(locations, expected)


if __name__ == "__main__":
    unittest.main()