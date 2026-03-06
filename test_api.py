import requests
import pytest
import math

BASE_URL = "https://reqres.in/api"
HEADERS  = {
    "Content-Type": "application/json",
    "x-api-key": "reqres_f165d44c66cc400a93add7a77d79fb8e"
}

def get(endpoint, params=None):
    return requests.get(BASE_URL + endpoint, headers=HEADERS, params=params)

def post(endpoint, body):
    return requests.post(BASE_URL + endpoint, headers=HEADERS, json=body)

def put(endpoint, body):
    return requests.put(BASE_URL + endpoint, headers=HEADERS, json=body)

def patch(endpoint, body):
    return requests.patch(BASE_URL + endpoint, headers=HEADERS, json=body)

def delete(endpoint):
    return requests.delete(BASE_URL + endpoint, headers=HEADERS)


class TestGetUsers:

    def test_get_users_status_200(self):
        r = get("/users", params={"page": 1})
        assert r.status_code == 200

    def test_get_users_returns_list(self):
        r = get("/users", params={"page": 1})
        assert "data" in r.json()
        assert len(r.json()["data"]) > 0

    def test_get_single_user_status_200(self):
        r = get("/users/2")
        assert r.status_code == 200
        assert r.json()["data"]["id"] == 2

    def test_user_has_required_fields(self):
        r = get("/users/2")
        user = r.json()["data"]
        for field in ["id", "email", "first_name", "last_name"]:
            assert field in user, f"Missing field: {field}"

    def test_user_not_found_returns_404(self):
        r = get("/users/9999")
        assert r.status_code == 404

    def test_page_2_different_from_page_1(self):
        p1 = {u["id"] for u in get("/users", params={"page": 1}).json()["data"]}
        p2 = {u["id"] for u in get("/users", params={"page": 2}).json()["data"]}
        assert len(p1 & p2) == 0

    def test_response_schema_has_all_keys(self):
        r = get("/users", params={"page": 1})
        for key in ["page", "per_page", "total", "total_pages", "data"]:
            assert key in r.json(), f"Missing key: {key}"


class TestCreateUser:

    def test_create_user_returns_201(self):
        r = post("/users", {"name": "Ravi", "job": "QA Engineer"})
        assert r.status_code == 201

    def test_created_user_has_id(self):
        r = post("/users", {"name": "Ravi", "job": "QA Engineer"})
        assert "id" in r.json()

    def test_created_user_data_matches_input(self):
        r = post("/users", {"name": "TestUser", "job": "Tester"})
        assert r.json()["name"] == "TestUser"
        assert r.json()["job"]  == "Tester"

    def test_create_user_has_timestamp(self):
        r = post("/users", {"name": "Ravi", "job": "QA"})
        assert "createdAt" in r.json()


class TestUpdateUser:

    def test_put_returns_200(self):
        r = put("/users/2", {"name": "Ravi Updated", "job": "Senior QA"})
        assert r.status_code == 200

    def test_put_response_has_updated_at(self):
        r = put("/users/2", {"name": "Ravi", "job": "QA"})
        assert "updatedAt" in r.json()

    def test_patch_returns_200(self):
        r = patch("/users/2", {"job": "Lead QA"})
        assert r.status_code == 200

    def test_patch_updates_correct_field(self):
        r = patch("/users/2", {"job": "DevOps Engineer"})
        assert r.json()["job"] == "DevOps Engineer"


class TestDeleteUser:

    def test_delete_returns_204(self):
        r = delete("/users/2")
        assert r.status_code == 204

    def test_delete_response_body_is_empty(self):
        r = delete("/users/2")
        assert r.text == ""


class TestAuth:

    def test_login_success_returns_token(self):
        r = post("/login", {"email": "eve.holt@reqres.in", "password": "cityslicka"})
        assert r.status_code == 200
        assert "token" in r.json()

    def test_login_missing_password_returns_400(self):
        r = post("/login", {"email": "eve.holt@reqres.in"})
        assert r.status_code == 400
        assert "error" in r.json()

    def test_register_success(self):
        r = post("/register", {"email": "eve.holt@reqres.in", "password": "pistol"})
        assert r.status_code == 200
        assert "token" in r.json()

    def test_register_missing_password_returns_400(self):
        r = post("/register", {"email": "sydney@fife.com"})
        assert r.status_code == 400


class TestQuality:

    def test_response_time_under_3_seconds(self):
        r = get("/users")
        assert r.elapsed.total_seconds() < 3

    def test_content_type_is_json(self):
        r = get("/users")
        assert "application/json" in r.headers["Content-Type"]

    def test_all_users_have_emails(self):
        r = get("/users", params={"page": 1})
        for user in r.json()["data"]:
            assert "@" in user["email"], f"Bad email: {user['email']}"

    def test_pagination_math_is_correct(self):
        r = get("/users", params={"page": 1})
        body = r.json()
        expected = math.ceil(body["total"] / body["per_page"])
        assert body["total_pages"] == expected
