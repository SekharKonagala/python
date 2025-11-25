##import requests
##resp=requests.get('http://127.0.0.1:8000/api/getemployeesapi/')
##print(resp)
##print(resp.json())


##import requests
##post_url='http://127.0.0.1:8000/api/getemployeesapi/'
##data={
##    "empno":27,
##    "empname":"kumar",
##    "salary":167000,
##    "department":2
##    }
##resp=requests.post(post_url,data)
##if resp.status_code==201:
##    print('Data inserted successfully')
##else:
##    print('Data is failed to insert')


import requests
credentials={
    "username":"ganesh",
    "password":"vcube@123",
    "email":"ganesh@gmail.com"
    }
register_url='http://127.0.0.1:8000/api/registerapi/'
resp=requests.post(register_url,credentials)
print(resp)
