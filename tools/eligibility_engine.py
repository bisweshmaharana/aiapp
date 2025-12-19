"""
Eligibility Engine Tool
Determines which government schemes a user is eligible for based on their information
"""

import json
from typing import Dict, List, Any
import os

class EligibilityEngine:
    def __init__(self, schemes_file: str):
        self.schemes_file = schemes_file
        self.schemes = self._load_schemes()
    
    def _load_schemes(self) -> List[Dict]:
        """Load schemes from JSON file"""
        if not os.path.exists(self.schemes_file):
            print(f"Error: Schemes file not found at {self.schemes_file}")
            return []
        
        try:
            with open(self.schemes_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                schemes = data.get('schemes', [])
                print(f"Loaded {len(schemes)} schemes from database.")
                return schemes
        except Exception as e:
            print(f"Error loading schemes: {str(e)}")
            return []
    
    def check_eligibility(self, user_info: Dict[str, Any]) -> List[Dict]:
        """
        Check which schemes the user is eligible for.
        """
        print(f"Checking eligibility for user: {user_info}")
        eligible_schemes = []
        
        # Reload schemes to ensure fresh data (helpful for dev/debugging)
        # In production this might be cached, but for this fix we want reliability
        self.schemes = self._load_schemes()
        
        for scheme in self.schemes:
            if self._is_eligible(user_info, scheme.get('eligibility', {})):
                eligible_schemes.append({
                    'id': scheme['id'],
                    'name': scheme['name'],
                    'name_en': scheme.get('name_en', ''),
                    'description': scheme['description'],
                    'benefits': scheme['benefits'],
                    'url': scheme.get('url', ''),
                    'application_steps': scheme.get('application_steps', [])
                })
        
        print(f"Found {len(eligible_schemes)} eligible schemes.")
        return eligible_schemes
    
    def _is_eligible(self, user_info: Dict, criteria: Dict) -> bool:
        """Check if user meets eligibility criteria with robust matching"""
        
        # 1. Check Age
        user_age = user_info.get('age')
        if user_age is not None:
            if criteria.get('age_min') and user_age < criteria['age_min']:
                return False
            if criteria.get('age_max') and user_age > criteria['age_max']:
                return False

        # 2. Check Income
        user_income = user_info.get('income')
        if user_income is not None:
            if criteria.get('income_max') and user_income > criteria['income_max']:
                return False

        # 3. Check Occupation (Flexible String Matching)
        req_occupations = criteria.get('occupation', [])
        if req_occupations:
            user_occ = str(user_info.get('occupation', '')).strip().lower()
            if not user_occ:
                return False # Occupation required but not provided
            
            # Check if user matches any required occupation (case-insensitive)
            # Handle list of strings
            match_found = False
            for req_occ in req_occupations:
                if req_occ.lower() in user_occ or user_occ in req_occ.lower():
                    match_found = True
                    break
            
            if not match_found:
                return False

        # 4. Check State/Location (Crucial Fix for Delhi/Bharat)
        req_state = criteria.get('state')
        if req_state:
            req_state_str = str(req_state).lower()
            user_loc = str(user_info.get('location', '')).lower()
            
            # Define National Keywords
            national_keys = ['bharat', 'india', '\u092d\u093e\u0930\u0924'] # bharat in hindi
            
            is_national_scheme = req_state_str in national_keys
            
            if is_national_scheme:
                # National schemes are valid for EVERYONE
                pass 
            else:
                # Specific State Scheme
                # Check for exact match or substring
                if req_state_str not in user_loc and user_loc not in req_state_str:
                    return False

        # 5. Check Land Ownership
        # If scheme requires land (true), user match have it properly
        if criteria.get('land_ownership') is True:
            # Default to False if missing
            if not user_info.get('land_ownership', False):
                return False
        
        # 6. Other Boolean Checks (Student, Pregnant, BPL)
        # Only check if strictly required by scheme (True)
        for field in ['student', 'pregnant', 'bpl_card']:
            if criteria.get(field) is True:
                if not user_info.get(field, False):
                    return False

        return True
