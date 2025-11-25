import json
data={
    "name":"sekhar",
    "age":21,
    "gender":None
    }
json_data=json.dumps(data)
print(json_data)
print(type(json_data))


# json to python
##import json
##data='{"name": "sekhar", "age": 21, "gender": null}'
##py_data=json.loads(data)
##print(py_data)
##print(type(py_data))
