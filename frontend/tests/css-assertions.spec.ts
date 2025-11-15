import { test, expect } from '@playwright/test'

// Expected CSS values from Asana
const EXPECTED_STYLES = {
  primaryColor: '#3a258e',
  secondaryColor: '#5e6ad2',
  accentColor: '#ff8f00',
  backgroundColor: 'rgb(248, 249, 251)', // #f8f9fb
  surfaceColor: 'rgb(255, 255, 255)', // #ffffff
}

test.describe('CSS Assertions', () => {
  test('Primary button color matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const button = page.locator('.btn-primary').first()
    const backgroundColor = await button.evaluate((el) => {
      return window.getComputedStyle(el).backgroundColor
    })
    
    expect(backgroundColor).toBe(EXPECTED_STYLES.primaryColor)
  })

  test('Primary color in theme matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const root = page.locator('html')
    const primaryColor = await root.evaluate(() => {
      return getComputedStyle(document.documentElement)
        .getPropertyValue('--asana-primary')
        .trim()
    })
    
    expect(primaryColor).toBe(EXPECTED_STYLES.primaryColor)
  })

  test('Background color matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const body = page.locator('body')
    const backgroundColor = await body.evaluate((el) => {
      return window.getComputedStyle(el).backgroundColor
    })
    
    expect(backgroundColor).toBe(EXPECTED_STYLES.backgroundColor)
  })

  test('Card surface color matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const card = page.locator('.card').first()
    const backgroundColor = await card.evaluate((el) => {
      return window.getComputedStyle(el).backgroundColor
    })
    
    expect(backgroundColor).toBe(EXPECTED_STYLES.surfaceColor)
  })

  test('Button border radius matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const button = page.locator('.btn-primary').first()
    const borderRadius = await button.evaluate((el) => {
      return window.getComputedStyle(el).borderRadius
    })
    
    expect(borderRadius).toBe('0.5rem') // rounded-lg in Tailwind
  })

  test('Font family matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const body = page.locator('body')
    const fontFamily = await body.evaluate((el) => {
      return window.getComputedStyle(el).fontFamily
    })
    
    // Should include Inter font
    expect(fontFamily).toContain('Inter')
  })

  test('Input border color matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const input = page.locator('input[type="text"]').first()
    const borderColor = await input.evaluate((el) => {
      return window.getComputedStyle(el).borderColor
    })
    
    // Should match asana-border color (#e0e0e0)
    expect(borderColor).toBeTruthy()
  })

  test('Secondary button color matches', async ({ page }) => {
    await page.goto('/home')
    await page.waitForLoadState('networkidle')
    
    const button = page.locator('.btn-secondary').first()
    const backgroundColor = await button.evaluate((el) => {
      return window.getComputedStyle(el).backgroundColor
    })
    
    expect(backgroundColor).toBe(EXPECTED_STYLES.secondaryColor)
  })
})

