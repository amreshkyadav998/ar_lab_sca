import React from 'react'
import { Card } from './Card'

interface Task {
  id: number
  name: string
  project: string
  dueDate: string
  completed: boolean
  priority?: 'high' | 'medium' | 'low'
}

interface TaskCardProps {
  task: Task
}

export function TaskCard({ task }: TaskCardProps) {
  const priorityColors = {
    high: 'bg-red-100 text-red-800',
    medium: 'bg-yellow-100 text-yellow-800',
    low: 'bg-green-100 text-green-800'
  }

  return (
    <Card className="hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between mb-2">
        <div className="flex-1">
          <h3 className={`font-semibold text-asana-text-primary ${task.completed ? 'line-through text-asana-text-secondary' : ''}`}>
            {task.name}
          </h3>
          <p className="text-sm text-asana-text-secondary mt-1">{task.project}</p>
        </div>
        <input
          type="checkbox"
          checked={task.completed}
          readOnly
          className="w-5 h-5 rounded border-asana-border text-asana-primary focus:ring-asana-primary"
        />
      </div>
      
      <div className="flex items-center justify-between mt-4">
        <span className="text-xs text-asana-text-secondary">Due: {task.dueDate}</span>
        {task.priority && (
          <span className={`text-xs px-2 py-1 rounded ${priorityColors[task.priority]}`}>
            {task.priority}
          </span>
        )}
      </div>
    </Card>
  )
}

