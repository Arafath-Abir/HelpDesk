import json
import urllib.request
import urllib.error

url = 'http://localhost:8000/api/accounts/debug/'
req = urllib.request.Request(url, headers={'Content-Type': 'application/json'})

try:
    response = urllib.request.urlopen(req)
    res_body = response.read().decode('utf-8')
    status = response.getcode()
except Exception as e:
    if hasattr(e, 'read'):
        res_body = e.read().decode('utf-8')
        status = getattr(e, 'code', 500)
    else:
        res_body = str(e)
        status = 500

with open('/Users/arafathabir/Code/Daffodil Help Desk/debug_login_response.json', 'w') as f:
    f.write(f"Status: {status}\n")
    f.write(res_body)
