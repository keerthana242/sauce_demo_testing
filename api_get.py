import requests
import pytest

url = "https://jsonplaceholder.typicode.com/posts/"

class API_TEST:
    def get(self,url):
        return requests.get(url)

obj = API_TEST()

def test_get():
    response = obj.get(url+"1")
    print(response.status_code)
    if response.status_code == 200:
        print("valid")
    else:
        print("Not valid")    
  