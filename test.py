import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

class TestJSONPlaceholderAPI:
    
    def test_get_post(self):
        response = requests.get(f"{BASE_URL}/posts/1")
        
        assert response.status_code == 200
        data = response.json()
        
        assert all(key in data for key in ['userId', 'id', 'title', 'body'])
        
        assert data['id'] == 1
        assert data['userId'] == 1
    
    def test_create_post(self):
        post_data = {
            "title": "foo",
            "body": "bar",
            "userId": 1
        }
        
        response = requests.post(f"{BASE_URL}/posts", json=post_data)
        
        assert response.status_code == 201
        data = response.json()
        
        assert all(key in data for key in ['title', 'body', 'userId', 'id'])
        
        assert data['title'] == post_data['title']
        assert data['body'] == post_data['body']
        assert data['userId'] == post_data['userId']
    
    def test_update_post(self):
        update_data = {
            "id": 1,
            "title": "updated title",
            "body": "updated body", 
            "userId": 1
        }
        
        response = requests.put(f"{BASE_URL}/posts/1", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        
        assert all(key in data for key in ['id', 'title', 'body', 'userId'])
        
        assert data['title'] == update_data['title']
        assert data['body'] == update_data['body']

def run_tests():
    test = TestJSONPlaceholderAPI()
    
    print("Testing JSONPlaceholder API")
    print("=" * 40)
    
    try:
        test.test_get_post()
        print("GET test passed")
        
        test.test_create_post() 
        print("POST test passed")
        
        test.test_update_post()
        print("PUT test passed")
        
        print("=" * 40)
        print("ALL TESTS PASSED!")
        
    except Exception as e:
        print(f"TEST FAILED: {e}")

if __name__ == "__main__":
    run_tests()