"""
Location Extractor Module using SpaCy NER
Extracts location entities (GPE, LOC) from natural language text.
"""

import spacy
from typing import List, Dict, Set


class LocationExtractor:
    """
    A class to extract location entities from text using SpaCy's NER.
    """
    
    def __init__(self, model_name: str = "en_core_web_sm"):
        """
        Initialize the LocationExtractor with a SpaCy model.
        
        Args:
            model_name (str): Name of the SpaCy model to load
        """
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            raise OSError(
                f"Model '{model_name}' not found. "
                f"Please install it using: python -m spacy download {model_name}"
            )
    
    def extract_locations(self, text: str) -> List[str]:
        """
        Extract location names from the input text.
        
        Args:
            text (str): Input text containing location mentions
            
        Returns:
            List[str]: List of unique location names found in the text
        """
        if not text or not isinstance(text, str):
            return []
        
        doc = self.nlp(text)
        locations = []
        
        for ent in doc.ents:
            # Filter for location entities (GPE: Geopolitical Entity, LOC: Location)
            if ent.label_ in ["GPE", "LOC"]:
                locations.append(ent.text)
        
        # Remove duplicates while preserving order
        return list(dict.fromkeys(locations))
    
    def extract_locations_with_details(self, text: str) -> List[Dict[str, any]]:
        """
        Extract locations with additional details (label, position).
        
        Args:
            text (str): Input text containing location mentions
            
        Returns:
            List[Dict]: List of dictionaries with location details
        """
        if not text or not isinstance(text, str):
            return []
        
        doc = self.nlp(text)
        locations = []
        
        for ent in doc.ents:
            if ent.label_ in ["GPE", "LOC"]:
                locations.append({
                    "text": ent.text,
                    "label": ent.label_,
                    "start": ent.start_char,
                    "end": ent.end_char
                })
        
        return locations
    
    def get_unique_locations(self, text: str) -> Set[str]:
        """
        Extract unique location names as a set.
        
        Args:
            text (str): Input text containing location mentions
            
        Returns:
            Set[str]: Set of unique location names
        """
        locations = self.extract_locations(text)
        return set(locations)