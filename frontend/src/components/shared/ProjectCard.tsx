import React from 'react'
import { Card } from './Card'

interface Project {
  id: number
  name: string
  color: string
  tasksCount: number
  description?: string
}

interface ProjectCardProps {
  project: Project
}

export function ProjectCard({ project }: ProjectCardProps) {
  return (
    <Card className="hover:shadow-md transition-shadow cursor-pointer">
      <div className="flex items-start mb-3">
        <div
          className="w-4 h-4 rounded-full mr-3 mt-1"
          style={{ backgroundColor: project.color }}
        />
        <div className="flex-1">
          <h3 className="font-semibold text-asana-text-primary mb-1">{project.name}</h3>
          {project.description && (
            <p className="text-sm text-asana-text-secondary">{project.description}</p>
          )}
        </div>
      </div>
      
      <div className="flex items-center justify-between mt-4 pt-4 border-t border-asana-border">
        <span className="text-sm text-asana-text-secondary">
          {project.tasksCount} {project.tasksCount === 1 ? 'task' : 'tasks'}
        </span>
        <button className="text-sm text-asana-primary hover:underline">View</button>
      </div>
    </Card>
  )
}

