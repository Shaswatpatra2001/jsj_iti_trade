import os
import json

def create_json_files():
    data_dir = 'iti_trade/data'
    
    # Create directory if it doesn't exist
    os.makedirs(data_dir, exist_ok=True)
    
    # Trades data
    trades_data = [
        {
            "id": "trade_001",
            "name": "Electrician",
            "category": "Engineering",
            "duration_months": 24,
            "description": "Comprehensive training in electrical systems, wiring, and safety protocols",
            "eligibility": "10th Pass with Science and Mathematics",
            "certification": "National Trade Certificate (NTC)",
            "job_prospects": ["Residential Electrician", "Industrial Electrician", "Maintenance Electrician"],
            "created_at": "2024-01-15T10:00:00Z",
            "updated_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "trade_002",
            "name": "Fitter",
            "category": "Mechanical",
            "duration_months": 18,
            "description": "Training in fitting, assembly, and maintenance of mechanical systems",
            "eligibility": "10th Pass",
            "certification": "National Trade Certificate (NTC)",
            "job_prospects": ["Mechanical Fitter", "Assembly Fitter", "Maintenance Fitter"],
            "created_at": "2024-01-15T10:00:00Z",
            "updated_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "trade_003",
            "name": "Computer Operator and Programming Assistant (COPA)",
            "category": "IT",
            "duration_months": 12,
            "description": "Training in computer operations, programming basics, and office automation",
            "eligibility": "10th Pass",
            "certification": "National Trade Certificate (NTC)",
            "job_prospects": ["Data Entry Operator", "Computer Operator", "Office Assistant"],
            "created_at": "2024-01-15T10:00:00Z",
            "updated_at": "2024-01-15T10:00:00Z"
        }
    ]
    
    # Skills data
    skills_data = [
        {
            "id": "skill_001",
            "trade_id": "trade_001",
            "name": "Electrical Wiring",
            "level": "intermediate",
            "description": "Installation and maintenance of electrical wiring systems",
            "practical_hours_required": 200,
            "certification_available": True,
            "created_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "skill_002",
            "trade_id": "trade_001",
            "name": "Circuit Analysis",
            "level": "advanced",
            "description": "Analysis and troubleshooting of electrical circuits",
            "practical_hours_required": 150,
            "certification_available": True,
            "created_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "skill_003",
            "trade_id": "trade_002",
            "name": "Mechanical Assembly",
            "level": "intermediate",
            "description": "Assembly of mechanical components and systems",
            "practical_hours_required": 180,
            "certification_available": True,
            "created_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "skill_004",
            "trade_id": "trade_003",
            "name": "Python Programming",
            "level": "beginner",
            "description": "Basic programming concepts using Python",
            "practical_hours_required": 100,
            "certification_available": True,
            "created_at": "2024-01-15T10:00:00Z"
        }
    ]
    
    # Job opportunities data
    jobs_data = [
        {
            "id": "job_001",
            "trade_id": "trade_001",
            "title": "Junior Electrician",
            "company": "Power Solutions Ltd.",
            "location": "Mumbai, Maharashtra",
            "salary_range": "₹15,000 - ₹25,000 per month",
            "employment_type": "full_time",
            "description": "Looking for a junior electrician to assist in residential electrical projects",
            "required_skills": ["Electrical Wiring", "Safety Protocols"],
            "experience_required": "0-1 years",
            "application_deadline": "2024-12-31T23:59:59Z",
            "contact_email": "career@powersolutions.com",
            "is_active": True,
            "created_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "job_002",
            "trade_id": "trade_002",
            "title": "Mechanical Fitter",
            "company": "Precision Engineering Corp.",
            "location": "Pune, Maharashtra",
            "salary_range": "₹18,000 - ₹30,000 per month",
            "employment_type": "full_time",
            "description": "Required mechanical fitter for assembly line operations",
            "required_skills": ["Mechanical Assembly", "Blueprint Reading"],
            "experience_required": "1-2 years",
            "application_deadline": "2024-11-30T23:59:59Z",
            "contact_email": "hr@precisionengg.com",
            "is_active": True,
            "created_at": "2024-01-15T10:00:00Z"
        },
        {
            "id": "job_003",
            "trade_id": "trade_003",
            "title": "Data Entry Operator",
            "company": "Tech Services India",
            "location": "Bangalore, Karnataka",
            "salary_range": "₹12,000 - ₹20,000 per month",
            "employment_type": "full_time",
            "description": "Data entry and computer operations position",
            "required_skills": ["Typing", "MS Office", "Basic Programming"],
            "experience_required": "0-1 years",
            "application_deadline": "2024-10-31T23:59:59Z",
            "contact_email": "jobs@techservices.com",
            "is_active": True,
            "created_at": "2024-01-15T10:00:00Z"
        }
    ]
    
    # Write trades.json
    with open(os.path.join(data_dir, 'trades.json'), 'w', encoding='utf-8') as f:
        json.dump(trades_data, f, indent=2, ensure_ascii=False)
    print("✅ trades.json created successfully!")
    
    # Write skills.json
    with open(os.path.join(data_dir, 'skills.json'), 'w', encoding='utf-8') as f:
        json.dump(skills_data, f, indent=2, ensure_ascii=False)
    print("✅ skills.json created successfully!")
    
    # Write job_opportunities.json
    with open(os.path.join(data_dir, 'job_opportunities.json'), 'w', encoding='utf-8') as f:
        json.dump(jobs_data, f, indent=2, ensure_ascii=False)
    print("✅ job_opportunities.json created successfully!")
    
    # Verify the files
    print("\n📁 Verifying files...")
    for filename in ['trades.json', 'skills.json', 'job_opportunities.json']:
        filepath = os.path.join(data_dir, filename)
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                print(f"✅ {filename}: {len(data)} items loaded successfully")
        except Exception as e:
            print(f"❌ {filename}: Error - {e}")

if __name__ == "__main__":
    create_json_files()