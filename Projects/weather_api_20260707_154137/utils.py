import json

def to_json(data):
    return json.dumps(data)

def from_json(json_data):
    return json.loads(json_data)