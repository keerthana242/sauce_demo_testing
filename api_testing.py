import requests
import pytest

url = "https://jsonplaceholder.typicode.com/posts/"
class Api_test:
    def get(self,url):
        return requests.get(url)
    def post(self,url,data):
        return requests.post(url,json=data)
    def put(self,url,data):
        return requests.put(url,json=data)
    def delete(self,url):
        return requests.delete(url)
    
obj = Api_test()
def test_get():
    response = obj.get(url+"1")
    print("GET:",response.status_code)
    assert response.status_code == 200

def test_post():
    data = { "title" : "python",
            "body" : "learning basics",
            "userId" : 1

    }
    response = obj.post(url,data)
    print("POST:",response.status_code)
    print(response.json())
    assert response.status_code == 201

def test_update():
    data = { "title" : "java",
            "body" : "learning basics",
            "userId" : 1
    }

    response=obj.put(url+"1",data)
    print("PUT:",response.status_code)
    print(response.json())
    assert response.status_code == 200

def test_delete():
    response=obj.delete(url+"1")
    print("DELETE:",response.status_code)
    print(response.json())
    assert response.status_code == 200


