import json
from lambda_function import lambda_handler
 
event = {"user_id": 1}
response = lambda_handler(event, None)
print(json.dumps(response, indent=2))