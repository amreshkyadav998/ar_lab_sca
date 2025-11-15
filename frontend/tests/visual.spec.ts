import { test, expect } from '@playwright/test'
import { PNG } from 'pngjs'
import pixelmatch from 'pixelmatch'
import fs from 'fs'
import path from 'path'

// Mask dynamic content selectors (timestamps, user-specific data, etc.)
const DYNAMIC_MASK_SELECTORS = [
  '[data-testid="timestamp"]',
  '[data-testid="user-name"]',
  '.task-due-date',
  '.task-count',
]

test.describe('Visual Regression Tests', () => {
  test('Home page visual match', async ({ page }) => {
    await page.goto('/home')
    
    // Wait for page to load
    await page.waitForLoadState('networkidle')
    
    // Mask dynamic content
    for (const selector of DYNAMIC_MASK_SELECTORS) {
      const elements = await page.locator(selector).all()
      for (const element of elements) {
        await element.evaluate((el: HTMLElement) => {
          el.style.visibility = 'hidden'
        })
      }
    }
    
    // Take screenshot
    const screenshot = await page.screenshot({ fullPage: true })
    
    // Compare with baseline (if exists)
    const baselinePath = path.join(__dirname, 'baselines', 'home-page.png')
    const actualPath = path.join(__dirname, 'actual', 'home-page.png')
    
    // Ensure directories exist
    fs.mkdirSync(path.dirname(actualPath), { recursive: true })
    fs.writeFileSync(actualPath, screenshot)
    
    if (fs.existsSync(baselinePath)) {
      const baseline = PNG.sync.read(fs.readFileSync(baselinePath))
      const actual = PNG.sync.read(screenshot)
      
      const diff = new PNG({ width: baseline.width, height: baseline.height })
      const numDiffPixels = pixelmatch(
        baseline.data,
        actual.data,
        diff.data,
        baseline.width,
        baseline.height,
        { threshold: 0.1 }
      )
      
      const diffPercentage = (numDiffPixels / (baseline.width * baseline.height)) * 100
      
      // Save diff image if differences found
      if (diffPercentage > 2) {
        fs.writeFileSync(
          path.join(__dirname, 'diff', 'home-page-diff.png'),
          PNG.sync.write(diff)
        )
      }
      
      expect(diffPercentage).toBeLessThan(2) // Allow 2% difference
    } else {
      // Create baseline on first run
      fs.mkdirSync(path.dirname(baselinePath), { recursive: true })
      fs.writeFileSync(baselinePath, screenshot)
      console.log('Baseline created for home page')
    }
  })

  test('Projects page visual match', async ({ page }) => {
    await page.goto('/projects')
    await page.waitForLoadState('networkidle')
    
    // Mask dynamic content
    for (const selector of DYNAMIC_MASK_SELECTORS) {
      const elements = await page.locator(selector).all()
      for (const element of elements) {
        await element.evaluate((el: HTMLElement) => {
          el.style.visibility = 'hidden'
        })
      }
    }
    
    const screenshot = await page.screenshot({ fullPage: true })
    const baselinePath = path.join(__dirname, 'baselines', 'projects-page.png')
    const actualPath = path.join(__dirname, 'actual', 'projects-page.png')
    
    fs.mkdirSync(path.dirname(actualPath), { recursive: true })
    fs.writeFileSync(actualPath, screenshot)
    
    if (fs.existsSync(baselinePath)) {
      const baseline = PNG.sync.read(fs.readFileSync(baselinePath))
      const actual = PNG.sync.read(screenshot)
      const diff = new PNG({ width: baseline.width, height: baseline.height })
      
      const numDiffPixels = pixelmatch(
        baseline.data,
        actual.data,
        diff.data,
        baseline.width,
        baseline.height,
        { threshold: 0.1 }
      )
      
      const diffPercentage = (numDiffPixels / (baseline.width * baseline.height)) * 100
      
      if (diffPercentage > 2) {
        fs.writeFileSync(
          path.join(__dirname, 'diff', 'projects-page-diff.png'),
          PNG.sync.write(diff)
        )
      }
      
      expect(diffPercentage).toBeLessThan(2)
    } else {
      fs.mkdirSync(path.dirname(baselinePath), { recursive: true })
      fs.writeFileSync(baselinePath, screenshot)
      console.log('Baseline created for projects page')
    }
  })

  test('Tasks page visual match', async ({ page }) => {
    await page.goto('/tasks')
    await page.waitForLoadState('networkidle')
    
    // Mask dynamic content
    for (const selector of DYNAMIC_MASK_SELECTORS) {
      const elements = await page.locator(selector).all()
      for (const element of elements) {
        await element.evaluate((el: HTMLElement) => {
          el.style.visibility = 'hidden'
        })
      }
    }
    
    const screenshot = await page.screenshot({ fullPage: true })
    const baselinePath = path.join(__dirname, 'baselines', 'tasks-page.png')
    const actualPath = path.join(__dirname, 'actual', 'tasks-page.png')
    
    fs.mkdirSync(path.dirname(actualPath), { recursive: true })
    fs.writeFileSync(actualPath, screenshot)
    
    if (fs.existsSync(baselinePath)) {
      const baseline = PNG.sync.read(fs.readFileSync(baselinePath))
      const actual = PNG.sync.read(screenshot)
      const diff = new PNG({ width: baseline.width, height: baseline.height })
      
      const numDiffPixels = pixelmatch(
        baseline.data,
        actual.data,
        diff.data,
        baseline.width,
        baseline.height,
        { threshold: 0.1 }
      )
      
      const diffPercentage = (numDiffPixels / (baseline.width * baseline.height)) * 100
      
      if (diffPercentage > 2) {
        fs.writeFileSync(
          path.join(__dirname, 'diff', 'tasks-page-diff.png'),
          PNG.sync.write(diff)
        )
      }
      
      expect(diffPercentage).toBeLessThan(2)
    } else {
      fs.mkdirSync(path.dirname(baselinePath), { recursive: true })
      fs.writeFileSync(baselinePath, screenshot)
      console.log('Baseline created for tasks page')
    }
  })
})

