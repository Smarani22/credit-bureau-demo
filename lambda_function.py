import json
import urllib.request
import ssl
 
def lambda_handler(event, context):
    user_id = event.get("user_id", 1)
    url = f"https://jsonplaceholder.typicode.com/posts/{user_id}"
    context = ssl._create_unverified_context()
 
    try:
        with urllib.request.urlopen(url,context=context) as response:
            data = json.loads(response.read().decode())
            
            # Transform into a fake credit bureau response
            credit_response = {
                "customerId": data["userId"],
                "reportId": data["id"],
                "fullName": data["title"],  # just using title as placeholder
                "creditScore": 750,  # fixed dummy value
                "status": "GOOD",
                "remarks": data["body"]
            }
 
            return {
                "statusCode": response.getcode(),
                "body": json.dumps(credit_response)
            }
 
    except Exception as e:
        return {
            "statusCode": 500,
            "body": f"Error calling API: {str(e)}"
        }