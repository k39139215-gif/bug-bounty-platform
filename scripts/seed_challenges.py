# Initial Seed Challenge Schema
import json

CHALLENGES = [
    {
        "id": "chal_01",
        "title": "SQL Injection in Search Parameters",
        "category": "Web Security",
        "points": 250,
        "difficulty": "Easy"
    },
    {
        "id": "chal_02",
        "title": "Prototype Pollution in Object Merger",
        "category": "JavaScript / Node",
        "points": 500,
        "difficulty": "Medium"
    }
]

def export_challenges_json():
    return json.dumps(CHALLENGES, indent=2)

if __name__ == '__main__':
    print(export_challenges_json())
