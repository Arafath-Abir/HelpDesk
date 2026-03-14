import json
import urllib.request

url = 'http://localhost:8000/api/accounts/login/'
data = json.dumps({'username': 'agent1', 'password': 'password123'}).encode('utf-8')
req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})

try:
    response = urllib.request.urlopen(req)
    res_body = response.read().decode('utf-8')
    status = response.getcode()
except urllib.error.HTTPError as e:
    res_body = e.read().decode('utf-8')
    status = e.code

with open('debug_login_response.json', 'w') as f:
    f.write(f"Status: {status}\n")
    f.write(res_body)
