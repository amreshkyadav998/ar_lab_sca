import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        asana: {
          primary: '#3a258e',
          secondary: '#5e6ad2',
          accent: '#ff8f00',
          background: '#f8f9fb',
          surface: '#ffffff',
          border: '#e0e0e0',
          text: {
            primary: '#0d0d0d',
            secondary: '#6b6b6b',
          }
        }
      },
      spacing: {
        '18': '4.5rem',
        '88': '22rem',
      },
      fontFamily: {
        sans: ['var(--font-inter)', 'system-ui', 'sans-serif'],
      },
      borderRadius: {
        'lg': '0.5rem',
        'xl': '0.75rem',
      }
    },
  },
  plugins: [],
}
export default config

