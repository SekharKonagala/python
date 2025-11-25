import requests
credentials={
    "username":"sekhar",
    "password":"sekhar@123",
    "email":"sekhar@gmail.com"
    }
register_url='http://127.0.0.1:8000/api/registerapi/'
resp=requests.post(register_url,credentials)
print(resp)
