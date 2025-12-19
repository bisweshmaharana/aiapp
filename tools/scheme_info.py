"""
Scheme Information Tool
Provides detailed information about government schemes
"""

import json
from typing import Dict, Optional
import os


class SchemeInfo:
    def __init__(self, schemes_file: str):
        self.schemes_file = schemes_file
        self.schemes = self._load_schemes()
    
    def _load_schemes(self) -> Dict:
        """Load schemes from JSON file"""
        if not os.path.exists(self.schemes_file):
            return {}
        
        with open(self.schemes_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            schemes_dict = {}
            for scheme in data.get('schemes', []):
                schemes_dict[scheme['id']] = scheme
            return schemes_dict
    
    def get_scheme_details(self, scheme_id: str) -> Optional[Dict]:
        """
        Get detailed information about a specific scheme
        
        Args:
            scheme_id: Scheme identifier
        
        Returns:
            Dictionary with scheme details or None if not found
        """
        return self.schemes.get(scheme_id)
    
    def get_application_steps(self, scheme_id: str) -> Optional[list]:
        """
        Get application steps for a scheme
        
        Args:
            scheme_id: Scheme identifier
        
        Returns:
            List of application steps in Odia
        """
        scheme = self.schemes.get(scheme_id)
        if scheme:
            return scheme.get('application_steps', [])
        return None
    
    def get_benefits(self, scheme_id: str) -> Optional[str]:
        """
        Get benefits description for a scheme
        
        Args:
            scheme_id: Scheme identifier
        
        Returns:
            Benefits description in Odia
        """
        scheme = self.schemes.get(scheme_id)
        if scheme:
            return scheme.get('benefits', '')
        return None
    
    def search_schemes(self, keyword: str) -> list:
        """
        Search schemes by keyword in name or description
        
        Args:
            keyword: Search keyword (in Odia or English)
        
        Returns:
            List of matching schemes
        """
        results = []
        keyword_lower = keyword.lower()
        
        for scheme_id, scheme in self.schemes.items():
            if (keyword_lower in scheme['name'].lower() or 
                keyword_lower in scheme['name_en'].lower() or
                keyword_lower in scheme['description'].lower()):
                results.append(scheme)
        
        return results
