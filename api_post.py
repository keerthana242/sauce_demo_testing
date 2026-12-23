import requests
import pytest

url = "https://jsonplaceholder.typicode.com/posts/"

class API_Test:
    def post(self,url,data):
        return requests.post(url,json=data)
obj = API_Test()
def test_post():
    data = {"title":"python","body":"learning","userid":1

    }
    response = obj.post(url,data)
    print(response.status_code)
    print(response.json())    