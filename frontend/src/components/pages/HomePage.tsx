'use client'

import { useState } from 'react'
import { TaskCard } from '../shared/TaskCard'
import { ProjectCard } from '../shared/ProjectCard'
import { Button } from '../shared/Button'
import { Input } from '../shared/Input'

// Mock data
const mockMyTasks = [
  { id: 1, name: 'Complete project proposal', project: 'Marketing', dueDate: '2024-01-15', completed: false },
  { id: 2, name: 'Review design mockups', project: 'Product', dueDate: '2024-01-14', completed: false },
  { id: 3, name: 'Update documentation', project: 'Engineering', dueDate: '2024-01-16', completed: true },
]

const mockProjects = [
  { id: 1, name: 'Marketing Campaign', color: '#ff8f00', tasksCount: 12 },
  { id: 2, name: 'Product Launch', color: '#5e6ad2', tasksCount: 8 },
  { id: 3, name: 'Website Redesign', color: '#3a258e', tasksCount: 24 },
]

export function HomePage() {
  const [searchQuery, setSearchQuery] = useState('')

  return (
    <div className="min-h-screen bg-asana-background">
      {/* Sidebar */}
      <aside className="fixed left-0 top-0 h-full w-64 bg-asana-surface border-r border-asana-border">
        <div className="p-4">
          <h1 className="text-2xl font-bold text-asana-primary mb-6">Asana</h1>
          <nav className="space-y-2">
            <a href="/home" className="block px-4 py-2 rounded-lg bg-asana-primary text-white">Home</a>
            <a href="/projects" className="block px-4 py-2 rounded-lg text-asana-text-secondary hover:bg-asana-background">Projects</a>
            <a href="/tasks" className="block px-4 py-2 rounded-lg text-asana-text-secondary hover:bg-asana-background">Tasks</a>
          </nav>
        </div>
      </aside>

      {/* Main Content */}
      <main className="ml-64 p-8">
        {/* Header */}
        <header className="mb-8">
          <h1 className="text-3xl font-bold text-asana-text-primary mb-2">Home</h1>
          <p className="text-asana-text-secondary">Welcome back! Here's what's happening.</p>
        </header>

        {/* Search */}
        <div className="mb-6">
          <Input
            type="text"
            placeholder="Search tasks, projects, and more..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full max-w-md"
          />
        </div>

        {/* My Tasks Section */}
        <section className="mb-8">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-semibold text-asana-text-primary">My Tasks</h2>
            <Button variant="primary">View All</Button>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {mockMyTasks.map((task) => (
              <TaskCard key={task.id} task={task} />
            ))}
          </div>
        </section>

        {/* Projects Section */}
        <section>
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-semibold text-asana-text-primary">My Projects</h2>
            <Button variant="secondary">View All</Button>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {mockProjects.map((project) => (
              <ProjectCard key={project.id} project={project} />
            ))}
          </div>
        </section>
      </main>
    </div>
  )
}

