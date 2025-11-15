'use client'

import { useState } from 'react'
import { ProjectCard } from '../shared/ProjectCard'
import { Button } from '../shared/Button'
import { Input } from '../shared/Input'

// Mock data
const mockProjects = [
  { id: 1, name: 'Marketing Campaign', color: '#ff8f00', tasksCount: 12, description: 'Q1 marketing initiatives' },
  { id: 2, name: 'Product Launch', color: '#5e6ad2', tasksCount: 8, description: 'New product release planning' },
  { id: 3, name: 'Website Redesign', color: '#3a258e', tasksCount: 24, description: 'Complete website overhaul' },
  { id: 4, name: 'Mobile App', color: '#26c281', tasksCount: 16, description: 'iOS and Android app development' },
  { id: 5, name: 'Analytics Dashboard', color: '#e74c3c', tasksCount: 6, description: 'Real-time analytics platform' },
  { id: 6, name: 'Content Strategy', color: '#9b59b6', tasksCount: 10, description: 'Content marketing planning' },
]

export function ProjectsPage() {
  const [searchQuery, setSearchQuery] = useState('')
  const [filteredProjects, setFilteredProjects] = useState(mockProjects)

  const handleSearch = (e: React.ChangeEvent<HTMLInputElement>) => {
    const query = e.target.value
    setSearchQuery(query)
    setFilteredProjects(
      mockProjects.filter(project =>
        project.name.toLowerCase().includes(query.toLowerCase())
      )
    )
  }

  return (
    <div className="min-h-screen bg-asana-background">
      {/* Sidebar */}
      <aside className="fixed left-0 top-0 h-full w-64 bg-asana-surface border-r border-asana-border">
        <div className="p-4">
          <h1 className="text-2xl font-bold text-asana-primary mb-6">Asana</h1>
          <nav className="space-y-2">
            <a href="/home" className="block px-4 py-2 rounded-lg text-asana-text-secondary hover:bg-asana-background">Home</a>
            <a href="/projects" className="block px-4 py-2 rounded-lg bg-asana-primary text-white">Projects</a>
            <a href="/tasks" className="block px-4 py-2 rounded-lg text-asana-text-secondary hover:bg-asana-background">Tasks</a>
          </nav>
        </div>
      </aside>

      {/* Main Content */}
      <main className="ml-64 p-8">
        {/* Header */}
        <header className="mb-8 flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-asana-text-primary mb-2">Projects</h1>
            <p className="text-asana-text-secondary">Manage all your projects in one place</p>
          </div>
          <Button variant="primary">+ New Project</Button>
        </header>

        {/* Search */}
        <div className="mb-6">
          <Input
            type="text"
            placeholder="Search projects..."
            value={searchQuery}
            onChange={handleSearch}
            className="w-full max-w-md"
          />
        </div>

        {/* Projects Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredProjects.map((project) => (
            <ProjectCard key={project.id} project={project} />
          ))}
        </div>

        {filteredProjects.length === 0 && (
          <div className="text-center py-12">
            <p className="text-asana-text-secondary">No projects found matching "{searchQuery}"</p>
          </div>
        )}
      </main>
    </div>
  )
}

