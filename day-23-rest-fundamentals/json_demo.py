import json

student = {"id": 5, "name": "Asha", "active": True, "mentor": None}

text = json.dumps(student)        # Python -> JSON text
print(text)
print(json.loads(text)["name"])   # JSON text -> Python
