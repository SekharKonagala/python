import requests
credentials={
    "username":"balu",
    "email":"balu@gmail.com",
    "password":"vcube@123"
    }
login_url='http://127.0.0.1:8000/api/loginapi/'
resp=requests.post(login_url,json=credentials)
print(resp)
print(resp.json())
tkn=resp.json()['token']
get_url='http://127.0.0.1:8000/api/getemployeesapi/?page=2'
resp=requests.get(get_url,
     headers={
    'Authorization':f'Token {tkn}'
    })
print(resp)
print(resp.json())
