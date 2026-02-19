from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

# Mock data for testing
mock_user = {"email": "test@example.com", "password": "password123"}
mock_otp = "123456"

# Test user signup
def test_signup():
    response = client.post("/api/v1/signup", json=mock_user)
    assert response.status_code == 200
    assert response.json()["message"] == "OTP sent to your email"

# Test OTP verification
# Simulate OTP storage for testing
from app.api.v1.routes import otp_storage
otp_storage[mock_user["email"]] = mock_otp

def test_verify_otp():
    response = client.post("/api/v1/verify", json={"email": mock_user["email"], "otp": mock_otp})
    assert response.status_code == 200
    assert response.json()["message"] == "Account verified and created successfully"

# Test food listing
def test_list_foods():
    response = client.get("/api/v1/foods")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# Test order creation
mock_order = {"user_email": mock_user["email"], "items": [{"food_id": 1, "quantity": 2}]}

def test_create_order():
    response = client.post("/api/v1/orders", json=mock_order)
    assert response.status_code == 200
    assert response.json()["message"] == "Order created successfully"