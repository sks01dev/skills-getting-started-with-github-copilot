from fastapi.testclient import TestClient

from src import app as app_module


def test_unregister_participant_removes_email_from_activity():
    # Arrange
    client = TestClient(app_module.app)
    activity_name = "Chess Club"
    email = "teststudent@mergington.edu"
    app_module.activities[activity_name]["participants"].append(email)

    try:
        # Act
        response = client.delete(
            f"/activities/{activity_name}/participants",
            params={"email": email},
        )

        # Assert
        assert response.status_code == 200
        assert email not in app_module.activities[activity_name]["participants"]
        assert response.json()["message"] == f"Removed {email} from {activity_name}"
    finally:
        if email in app_module.activities[activity_name]["participants"]:
            app_module.activities[activity_name]["participants"].remove(email)
