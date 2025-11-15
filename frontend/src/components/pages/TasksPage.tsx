'use client'

import { useState } from 'react'
import { TaskCard } from '../shared/TaskCard'
import { Button } from '../shared/Button'
import { Input } from '../shared/Input'

// Mock data
const mockTasks = [
  { id: 1, name: 'Complete project proposal', project: 'Marketing', dueDate: '2024-01-15', completed: false, priority: 'high' },
  { id: 2, name: 'Review design mockups', project: 'Product', dueDate: '2024-01-14', completed: false, priority: 'medium' },
  { id: 3, name: 'Update documentation', project: 'Engineering', dueDate: '2024-01-16', completed: true, priority: 'low' },
  { id: 4, name: 'Schedule team meeting', project: 'Operations', dueDate: '2024-01-13', completed: false, priority: 'high' },
  { id: 5, name: 'Prepare presentation', project: 'Marketing', dueDate: '2024-01-17', completed: false, priority: 'medium' },
  { id: 6, name: 'Fix bug in login flow', project: 'Engineering', dueDate: '2024-01-12', completed: false, priority: 'high' },
]

export function TasksPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [filter, setFilter] = useState<'all' | 'completed' | 'pending'>('all')
  const [filteredTasks, setFilteredTasks] = useState(mockTasks)

  const handleSearch = (e: React.ChangeEvent<HTMLInputElement>) => {
    const query = e.target.value
    setSearchQuery(query)
    applyFilters(query, filter)
  }

  const handleFilterChange = (newFilter: 'all' | 'completed' | 'pending') => {
    setFilter(newFilter)
    applyFilters(searchQuery, newFilter)
  }

  const applyFilters = (query: string, filterType: 'all' | 'completed' | 'pending') => {
    let tasks = mockTasks

    // Apply completion filter
    if (filterType === 'completed') {
      tasks = tasks.filter(task => task.completed)
    } else if (filterType === 'pending') {
      tasks = tasks.filter(task => !task.completed)
    }

    // Apply search query
    if (query) {
      tasks = tasks.filter(task =>
        task.name.toLowerCase().includes(query.toLowerCase()) ||
        task.project.toLowerCase().includes(query.toLowerCase())
      )
    }

    setFilteredTasks(tasks)
  }

  return (
    <div className="min-h-screen bg-asana-background">
      {/* Sidebar */}
      <aside className="fixed left-0 top-0 h-full w-64 bg-asana-surface border-r border-asana-border">
        <div className="p-4">
          <h1 className="text-2xl font-bold text-asana-primary mb-6">Asana</h1>
          <nav className="space-y-2">
            <a href="/home" className="block px-4 py-2 rounded-lg text-asana-text-secondary hover:bg-asana-background">Home</a>
            <a href="/projects" className="block px-4 py-2 rounded-lg text-asana-text-secondary hover:bg-asana-background">Projects</a>
            <a href="/tasks" className="block px-4 py-2 rounded-lg bg-asana-primary text-white">Tasks</a>
          </nav>
        </div>
      </aside>

      {/* Main Content */}
      <main className="ml-64 p-8">
        {/* Header */}
        <header className="mb-8 flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-asana-text-primary mb-2">Tasks</h1>
            <p className="text-asana-text-secondary">Manage and track all your tasks</p>
          </div>
          <Button variant="primary">+ New Task</Button>
        </header>

        {/* Filters */}
        <div className="mb-6 flex items-center gap-4">
          <Input
            type="text"
            placeholder="Search tasks..."
            value={searchQuery}
            onChange={handleSearch}
            className="w-full max-w-md"
          />
          <div className="flex gap-2">
            <Button
              variant={filter === 'all' ? 'primary' : 'secondary'}
              onClick={() => handleFilterChange('all')}
            >
              All
            </Button>
            <Button
              variant={filter === 'pending' ? 'primary' : 'secondary'}
              onClick={() => handleFilterChange('pending')}
            >
              Pending
            </Button>
            <Button
              variant={filter === 'completed' ? 'primary' : 'secondary'}
              onClick={() => handleFilterChange('completed')}
            >
              Completed
            </Button>
          </div>
        </div>

        {/* Tasks Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {filteredTasks.map((task) => (
            <TaskCard key={task.id} task={task} />
          ))}
        </div>

        {filteredTasks.length === 0 && (
          <div className="text-center py-12">
            <p className="text-asana-text-secondary">No tasks found matching your criteria</p>
          </div>
        )}
      </main>
    </div>
  )
}

