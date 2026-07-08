from urllib.parse import quote


def test_unregister_participant_from_activity(client):
    activity_name = "Chess Club"
    email = "michael@mergington.edu"

    response = client.delete(
        f"/activities/{quote(activity_name)}/participants/{quote(email)}"
    )

    assert response.status_code == 200
    assert response.json()["message"] == f"Removed {email} from {activity_name}"

    activities = client.get("/activities").json()
    assert email not in activities[activity_name]["participants"]


def test_unregister_unknown_participant_returns_404(client):
    response = client.delete(
        "/activities/Chess Club/participants/not-a-member@example.edu"
    )

    assert response.status_code == 404
