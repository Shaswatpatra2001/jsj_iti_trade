import json
import os
from typing import List, Dict, Any, Optional

class ITITradeService:
    def __init__(self):
        # Get the absolute path to the data directory
        current_dir = os.path.dirname(__file__)
        self.data_dir = os.path.join(current_dir, 'data')
        print(f"Data directory: {self.data_dir}")  # Debug print
    
    def _load_json_data(self, filename: str) -> List[Dict[str, Any]]:
        """Load JSON data from file"""
        try:
            filepath = os.path.join(self.data_dir, filename)
            print(f"Loading file: {filepath}")  # Debug print
            
            # Check if file exists
            if not os.path.exists(filepath):
                print(f"File not found: {filepath}")
                return []
            
            with open(filepath, 'r', encoding='utf-8') as file:
                data = json.load(file)
                print(f"Loaded {len(data)} items from {filename}")  # Debug print
                return data
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Error loading {filename}: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error loading {filename}: {e}")
            return []
    
    def get_all_trades(self) -> List[Dict[str, Any]]:
        """Get all ITI trades"""
        return self._load_json_data('trades.json')
    
    def get_trade_by_id(self, trade_id: str) -> Optional[Dict[str, Any]]:
        """Get trade by ID"""
        trades = self.get_all_trades()
        print(f"Searching for trade_id: {trade_id} in {len(trades)} trades")  # Debug print
        for trade in trades:
            print(f"Checking trade: {trade.get('id')}")  # Debug print
        return next((trade for trade in trades if trade.get('id') == trade_id), None)
    
    def get_trades_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Get trades by category"""
        trades = self.get_all_trades()
        return [trade for trade in trades if trade.get('category', '').lower() == category.lower()]
    
    def get_all_skills(self) -> List[Dict[str, Any]]:
        """Get all skills"""
        return self._load_json_data('skills.json')
    
    def get_skills_by_trade(self, trade_id: str) -> List[Dict[str, Any]]:
        """Get skills by trade ID"""
        skills = self.get_all_skills()
        return [skill for skill in skills if skill.get('trade_id') == trade_id]
    
    def get_skill_by_id(self, skill_id: str) -> Optional[Dict[str, Any]]:
        """Get skill by ID"""
        skills = self.get_all_skills()
        return next((skill for skill in skills if skill.get('id') == skill_id), None)
    
    def get_all_job_opportunities(self) -> List[Dict[str, Any]]:
        """Get all job opportunities"""
        return self._load_json_data('job_opportunities.json')
    
    def get_jobs_by_trade(self, trade_id: str) -> List[Dict[str, Any]]:
        """Get job opportunities by trade ID"""
        jobs = self.get_all_job_opportunities()
        return [job for job in jobs if job.get('trade_id') == trade_id]
    
    def get_job_by_id(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Get job opportunity by ID"""
        jobs = self.get_all_job_opportunities()
        return next((job for job in jobs if job.get('id') == job_id), None)
    
    def search_jobs(self, query: str, location: str = None) -> List[Dict[str, Any]]:
        """Search job opportunities"""
        jobs = self.get_all_job_opportunities()
        results = []
        
        for job in jobs:
            # Convert required_skills list to string for searching
            skills_str = ' '.join(job.get('required_skills', []))
            
            if (query.lower() in job.get('title', '').lower() or 
                query.lower() in job.get('description', '').lower() or
                query.lower() in skills_str.lower()):
                
                if location and location.lower() not in job.get('location', '').lower():
                    continue
                    
                results.append(job)
        
        return results

# Singleton instance
iti_trade_service = ITITradeService()