import json
import os

def test_json_files():
    data_dir = 'iti_trade/data'
    
    files_to_test = ['trades.json', 'skills.json', 'job_opportunities.json']
    
    for filename in files_to_test:
        filepath = os.path.join(data_dir, filename)
        print(f"\nTesting {filename}...")
        print(f"File exists: {os.path.exists(filepath)}")
        print(f"File size: {os.path.getsize(filepath)} bytes")
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                print(f"First 100 chars: {content[:100]}...")
                
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
                print(f"✅ Successfully loaded {len(data)} items from {filename}")
                
        except json.JSONDecodeError as e:
            print(f"❌ JSON decode error: {e}")
        except Exception as e:
            print(f"❌ Other error: {e}")

if __name__ == "__main__":
    test_json_files()