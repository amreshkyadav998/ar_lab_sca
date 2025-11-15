# Fix Frontend React Error

The error "Cannot read properties of null (reading 'useReducer')" is caused by a version mismatch in React types.

## Quick Fix

Run these commands in the `frontend` directory:

### Option 1: Using npm (Recommended)

```bash
cd frontend

# Delete node_modules and lock files
Remove-Item -Recurse -Force node_modules
Remove-Item -Force yarn.lock, package-lock.json -ErrorAction SilentlyContinue

# Clean install
npm install

# Start dev server
npm run dev
```

### Option 2: Using yarn

```bash
cd frontend

# Delete node_modules
Remove-Item -Recurse -Force node_modules

# Reinstall
yarn install

# Start dev server
yarn dev
```

## What was fixed:

1. ✅ Updated `@types/react` from 19.2.5 to ^18.2.0 to match React 18.2.0
2. ✅ Updated TypeScript version to ^5.3.0 (was 5.9.3, which might cause issues)
3. ✅ Ensured React and React DOM versions match

After reinstalling, the frontend should work correctly.

