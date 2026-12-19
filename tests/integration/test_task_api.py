def test_create_list_get_update_and_delete_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Prepare briefing", "description": "For Monday"},
    )
    assert create_response.status_code == 201
    task = create_response.json()
    task_id = task["id"]
    assert task["title"] == "Prepare briefing"
    assert task["completed"] is False

    assert client.get("/tasks").json() == [task]
    assert client.get(f"/tasks/{task_id}").json() == task

    update_response = client.put(
        f"/tasks/{task_id}",
        json={"description": "Updated", "completed": True},
    )
    assert update_response.status_code == 200
    assert update_response.json()["description"] == "Updated"
    assert update_response.json()["completed"] is True

    delete_response = client.delete(f"/tasks/{task_id}")
    assert delete_response.status_code == 204
    assert client.get(f"/tasks/{task_id}").status_code == 404


def test_blank_title_is_invalid(client):
    response = client.post("/tasks", json={"title": "   "})

    assert response.status_code == 422


def test_missing_task_returns_meaningful_error(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()
