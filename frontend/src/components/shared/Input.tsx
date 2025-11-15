import React from 'react'

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement> {}

export function Input({ className = '', ...props }: InputProps) {
  return (
    <input
      className={`px-4 py-2 rounded-lg border border-asana-border bg-asana-surface text-asana-text-primary placeholder-asana-text-secondary focus:outline-none focus:ring-2 focus:ring-asana-primary focus:border-transparent ${className}`}
      {...props}
    />
  )
}

