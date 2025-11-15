// API client for frontend-backend communication

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface Task {
  id: number;
  name: string;
  description?: string;
  completed: boolean;
  due_date?: string;
  priority: 'low' | 'medium' | 'high';
  project_id: number;
  assignee_id?: number;
}

export interface Project {
  id: number;
  name: string;
  description?: string;
  color: string;
  workspace_id: number;
  owner_id?: number;
}

export async function fetchTasks(params?: {
  project_id?: number;
  completed?: boolean;
  assignee_id?: number;
}): Promise<Task[]> {
  const queryParams = new URLSearchParams();
  if (params?.project_id) queryParams.append('project_id', params.project_id.toString());
  if (params?.completed !== undefined) queryParams.append('completed', params.completed.toString());
  if (params?.assignee_id) queryParams.append('assignee_id', params.assignee_id.toString());

  const response = await fetch(`${API_URL}/api/v1/tasks?${queryParams}`);
  if (!response.ok) throw new Error('Failed to fetch tasks');
  return response.json();
}

export async function fetchProjects(params?: {
  workspace_id?: number;
}): Promise<Project[]> {
  const queryParams = new URLSearchParams();
  if (params?.workspace_id) queryParams.append('workspace_id', params.workspace_id.toString());

  const response = await fetch(`${API_URL}/api/v1/projects?${queryParams}`);
  if (!response.ok) throw new Error('Failed to fetch projects');
  return response.json();
}

export async function createTask(task: Partial<Task>): Promise<Task> {
  const response = await fetch(`${API_URL}/api/v1/tasks`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(task),
  });
  if (!response.ok) throw new Error('Failed to create task');
  return response.json();
}

export async function updateTask(taskId: number, task: Partial<Task>): Promise<Task> {
  const response = await fetch(`${API_URL}/api/v1/tasks/${taskId}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(task),
  });
  if (!response.ok) throw new Error('Failed to update task');
  return response.json();
}

export async function createProject(project: Partial<Project>): Promise<Project> {
  const response = await fetch(`${API_URL}/api/v1/projects`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(project),
  });
  if (!response.ok) throw new Error('Failed to create project');
  return response.json();
}

