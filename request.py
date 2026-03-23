#importing python request libraryand URL lib 
import request, urllib3

#Suppressing SSL warning s
urllib3.disable_warnings() 

#target vraibles
target = "http://127.0.0.1"

#GET HTTP request
#=================
r = request.get(target, timeout=5, verify=False)
#prin HTTP response and status code 
print(r.status_code, r.headers, r.text[:300])


#POST HTTP request
r = request.post(f"{target}/login",
                 data={"username": "admin", "password": "admin"}, # Post reuwst Payload
                 verify=False)
print(r.status_code, r.url) # print http repsonve stats code and URL


# Custom HTTP header using request library 

headers = {
    "User-Agent": "Mozilla/5.0",
    "X-Forward-For": "127.0.0.1",
}

# sending request and setting headers  attrib to headers var
r = request.get(target, headers=headers)

# Session - Maintain cookies aoss reqruests
# creating session 0bject
session = request.Session()

#sending session 
session.post(f"{target}/login", data={"user": "admin", "pass": "admin"})

# If sesson is authenticated then you will be giving access tot he /dashbaord route just like a normal route  
r = session.get(f"{target}/dashboard")