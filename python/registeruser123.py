##import requests
##credentials={
##    "username":"rameshk",
##    "password":"sekhar@123",
##    "email":"rameshk@gmail.com"
##    }
##register_url='http://127.0.0.1:8000/api/registerapi/'
##resp=requests.post(register_url,json=credentials)
##print(resp)
##print(resp.status_code)
##print(resp.text)
##

import requests
credentials={
    "username":"chanti",
    "password":"chanti@123"
    }
login_url='http://127.0.0.1:8000/api/loginapi/'
resp=requests.post(login_url,credentials)
print(resp)
print(resp.json())

get_url='http://127.0.0.1:8000/api/getemployeesapi/'
resp=requests.get(get_url)
print(resp)
print(resp.json())
