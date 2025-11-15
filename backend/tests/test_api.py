import pytest
from fastapi import status
from datetime import datetime, timedelta


# User Tests
class TestUsers:
    def test_create_user(self, client):
        """Test creating a user with valid data"""
        response = client.post(
            "/api/v1/users",
            json={"email": "test@example.com", "name": "Test User"}
        )
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["email"] == "test@example.com"
        assert data["name"] == "Test User"
        assert "id" in data

    def test_create_user_duplicate_email(self, client):
        """Test creating a user with duplicate email"""
        client.post(
            "/api/v1/users",
            json={"email": "test@example.com", "name": "Test User"}
        )
        response = client.post(
            "/api/v1/users",
            json={"email": "test@example.com", "name": "Another User"}
        )
        assert response.status_code == status.HTTP_400_BAD_REQUEST

    def test_create_user_invalid_email(self, client):
        """Test creating a user with invalid email"""
        response = client.post(
            "/api/v1/users",
            json={"email": "not-an-email", "name": "Test User"}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_user_empty_email(self, client):
        """Test creating a user with empty email"""
        response = client.post(
            "/api/v1/users",
            json={"email": "", "name": "Test User"}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_user_null_email(self, client):
        """Test creating a user with null email"""
        response = client.post(
            "/api/v1/users",
            json={"name": "Test User"}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_user_long_email(self, client):
        """Test creating a user with very long email"""
        long_email = "a" * 250 + "@example.com"
        response = client.post(
            "/api/v1/users",
            json={"email": long_email, "name": "Test User"}
        )
        # Should fail validation or be truncated
        assert response.status_code in [status.HTTP_422_UNPROCESSABLE_ENTITY, status.HTTP_400_BAD_REQUEST]

    def test_create_user_special_characters_in_email(self, client):
        """Test creating a user with special characters in email"""
        response = client.post(
            "/api/v1/users",
            json={"email": "test+tag@example.com", "name": "Test User"}
        )
        assert response.status_code == status.HTTP_201_CREATED

    def test_get_user(self, client):
        """Test getting a user by ID"""
        create_response = client.post(
            "/api/v1/users",
            json={"email": "test@example.com", "name": "Test User"}
        )
        user_id = create_response.json()["id"]

        response = client.get(f"/api/v1/users/{user_id}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == user_id

    def test_get_user_not_found(self, client):
        """Test getting a non-existent user"""
        response = client.get("/api/v1/users/99999")
        assert response.status_code == status.HTTP_404_NOT_FOUND


# Project Tests
class TestProjects:
    def test_create_project(self, client):
        """Test creating a project with valid data"""
        response = client.post(
            "/api/v1/projects",
            json={
                "name": "Test Project",
                "description": "A test project",
                "color": "#3a258e",
                "workspace_id": 1
            }
        )
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "Test Project"
        assert "id" in data

    def test_create_project_empty_name(self, client):
        """Test creating a project with empty name"""
        response = client.post(
            "/api/v1/projects",
            json={"name": "", "workspace_id": 1}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_project_null_name(self, client):
        """Test creating a project with null name"""
        response = client.post(
            "/api/v1/projects",
            json={"workspace_id": 1}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_project_very_long_name(self, client):
        """Test creating a project with very long name"""
        long_name = "a" * 300
        response = client.post(
            "/api/v1/projects",
            json={"name": long_name, "workspace_id": 1}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_project_special_characters_in_name(self, client):
        """Test creating a project with special characters"""
        response = client.post(
            "/api/v1/projects",
            json={"name": "Project!@#$%^&*()", "workspace_id": 1}
        )
        assert response.status_code == status.HTTP_201_CREATED

    def test_create_project_invalid_color(self, client):
        """Test creating a project with invalid color"""
        response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "color": "invalid", "workspace_id": 1}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_project_null_color(self, client):
        """Test creating a project with null color (should use default)"""
        response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        assert response.status_code == status.HTTP_201_CREATED
        assert response.json()["color"] == "#3a258e"

    def test_get_projects(self, client):
        """Test getting list of projects"""
        # Create some projects
        for i in range(5):
            client.post(
                "/api/v1/projects",
                json={"name": f"Project {i}", "workspace_id": 1}
            )

        response = client.get("/api/v1/projects")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()) == 5

    def test_get_projects_with_pagination(self, client):
        """Test getting projects with pagination"""
        for i in range(10):
            client.post(
                "/api/v1/projects",
                json={"name": f"Project {i}", "workspace_id": 1}
            )

        response = client.get("/api/v1/projects?skip=0&limit=5")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()) == 5

    def test_get_project(self, client):
        """Test getting a project by ID"""
        create_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = create_response.json()["id"]

        response = client.get(f"/api/v1/projects/{project_id}")
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["id"] == project_id

    def test_update_project(self, client):
        """Test updating a project"""
        create_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = create_response.json()["id"]

        response = client.put(
            f"/api/v1/projects/{project_id}",
            json={"name": "Updated Project"}
        )
        assert response.status_code == status.HTTP_200_OK
        assert response.json()["name"] == "Updated Project"

    def test_update_project_empty_name(self, client):
        """Test updating a project with empty name"""
        create_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = create_response.json()["id"]

        response = client.put(
            f"/api/v1/projects/{project_id}",
            json={"name": ""}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_delete_project(self, client):
        """Test deleting a project"""
        create_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = create_response.json()["id"]

        response = client.delete(f"/api/v1/projects/{project_id}")
        assert response.status_code == status.HTTP_204_NO_CONTENT

        # Verify it's deleted
        get_response = client.get(f"/api/v1/projects/{project_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND


# Task Tests
class TestTasks:
    def test_create_task(self, client):
        """Test creating a task with valid data"""
        # First create a project
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        task_response = client.post(
            "/api/v1/tasks",
            json={
                "name": "Test Task",
                "description": "A test task",
                "project_id": project_id,
                "priority": "high"
            }
        )
        assert task_response.status_code == status.HTTP_201_CREATED
        data = task_response.json()
        assert data["name"] == "Test Task"
        assert data["priority"] == "high"

    def test_create_task_empty_name(self, client):
        """Test creating a task with empty name"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        response = client.post(
            "/api/v1/tasks",
            json={"name": "", "project_id": project_id}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_task_null_name(self, client):
        """Test creating a task with null name"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        response = client.post(
            "/api/v1/tasks",
            json={"project_id": project_id}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_task_very_long_name(self, client):
        """Test creating a task with very long name"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        long_name = "a" * 600
        response = client.post(
            "/api/v1/tasks",
            json={"name": long_name, "project_id": project_id}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_task_special_characters(self, client):
        """Test creating a task with special characters"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        response = client.post(
            "/api/v1/tasks",
            json={"name": "Task!@#$%^&*()", "project_id": project_id}
        )
        assert response.status_code == status.HTTP_201_CREATED

    def test_create_task_invalid_priority(self, client):
        """Test creating a task with invalid priority"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        response = client.post(
            "/api/v1/tasks",
            json={"name": "Test Task", "project_id": project_id, "priority": "invalid"}
        )
        assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    def test_create_task_invalid_project_id(self, client):
        """Test creating a task with invalid project ID"""
        response = client.post(
            "/api/v1/tasks",
            json={"name": "Test Task", "project_id": 99999}
        )
        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_create_task_with_due_date(self, client):
        """Test creating a task with due date"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        due_date = (datetime.now() + timedelta(days=7)).isoformat()
        response = client.post(
            "/api/v1/tasks",
            json={
                "name": "Test Task",
                "project_id": project_id,
                "due_date": due_date
            }
        )
        assert response.status_code == status.HTTP_201_CREATED
        assert response.json()["due_date"] is not None

    def test_get_tasks(self, client):
        """Test getting list of tasks"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        # Create some tasks
        for i in range(5):
            client.post(
                "/api/v1/tasks",
                json={"name": f"Task {i}", "project_id": project_id}
            )

        response = client.get("/api/v1/tasks")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()) == 5

    def test_get_tasks_filter_by_completed(self, client):
        """Test filtering tasks by completed status"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        # Create completed and pending tasks
        for i in range(3):
            client.post(
                "/api/v1/tasks",
                json={"name": f"Completed Task {i}", "project_id": project_id, "completed": True}
            )
            client.post(
                "/api/v1/tasks",
                json={"name": f"Pending Task {i}", "project_id": project_id, "completed": False}
            )

        # Get only completed tasks
        response = client.get("/api/v1/tasks?completed=true")
        assert response.status_code == status.HTTP_200_OK
        assert all(task["completed"] for task in response.json())

    def test_get_tasks_filter_by_project(self, client):
        """Test filtering tasks by project"""
        project1_response = client.post(
            "/api/v1/projects",
            json={"name": "Project 1", "workspace_id": 1}
        )
        project1_id = project1_response.json()["id"]

        project2_response = client.post(
            "/api/v1/projects",
            json={"name": "Project 2", "workspace_id": 1}
        )
        project2_id = project2_response.json()["id"]

        # Create tasks for each project
        for i in range(3):
            client.post(
                "/api/v1/tasks",
                json={"name": f"Task {i}", "project_id": project1_id}
            )
            client.post(
                "/api/v1/tasks",
                json={"name": f"Task {i}", "project_id": project2_id}
            )

        # Get tasks for project 1
        response = client.get(f"/api/v1/tasks?project_id={project1_id}")
        assert response.status_code == status.HTTP_200_OK
        assert all(task["project_id"] == project1_id for task in response.json())

    def test_update_task(self, client):
        """Test updating a task"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        task_response = client.post(
            "/api/v1/tasks",
            json={"name": "Test Task", "project_id": project_id}
        )
        task_id = task_response.json()["id"]

        update_response = client.put(
            f"/api/v1/tasks/{task_id}",
            json={"name": "Updated Task", "completed": True}
        )
        assert update_response.status_code == status.HTTP_200_OK
        assert update_response.json()["name"] == "Updated Task"
        assert update_response.json()["completed"] == True

    def test_delete_task(self, client):
        """Test deleting a task"""
        project_response = client.post(
            "/api/v1/projects",
            json={"name": "Test Project", "workspace_id": 1}
        )
        project_id = project_response.json()["id"]

        task_response = client.post(
            "/api/v1/tasks",
            json={"name": "Test Task", "project_id": project_id}
        )
        task_id = task_response.json()["id"]

        delete_response = client.delete(f"/api/v1/tasks/{task_id}")
        assert delete_response.status_code == status.HTTP_204_NO_CONTENT

        # Verify it's deleted
        get_response = client.get(f"/api/v1/tasks/{task_id}")
        assert get_response.status_code == status.HTTP_404_NOT_FOUND


# Workspace Tests
class TestWorkspaces:
    def test_create_workspace(self, client):
        """Test creating a workspace"""
        response = client.post(
            "/api/v1/workspaces",
            json={"name": "Test Workspace", "description": "A test workspace"}
        )
        assert response.status_code == status.HTTP_201_CREATED
        data = response.json()
        assert data["name"] == "Test Workspace"

    def test_get_workspaces(self, client):
        """Test getting list of workspaces"""
        for i in range(3):
            client.post(
                "/api/v1/workspaces",
                json={"name": f"Workspace {i}"}
            )

        response = client.get("/api/v1/workspaces")
        assert response.status_code == status.HTTP_200_OK
        assert len(response.json()) == 3

