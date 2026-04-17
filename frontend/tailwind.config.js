/** @type {import('tailwindcss').Config} */
export default {
  content: [
    './index.html',
    './src/**/*.{vue,js,ts,jsx,tsx}'
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#007AFF',
          hover: '#0051D5',
          pressed: '#004BB8'
        },
        macos: {
          bg: {
            primary: '#F5F5F7',
            card: 'rgba(255, 255, 255, 0.8)',
            sidebar: 'rgba(245, 245, 247, 0.9)'
          },
          text: {
            primary: '#1D1D1F',
            secondary: '#86868B',
            tertiary: '#AEAEB2'
          },
          border: 'rgba(0, 0, 0, 0.08)'
        }
      },
      borderRadius: {
        'macos-sm': '8px',
        'macos-md': '10px',
        'macos-lg': '12px',
        'macos-xl': '16px'
      },
      boxShadow: {
        'macos-sm': '0 1px 4px rgba(0, 0, 0, 0.05)',
        'macos-md': '0 2px 8px rgba(0, 0, 0, 0.08)',
        'macos-lg': '0 4px 16px rgba(0, 0, 0, 0.12)'
      },
      backdropBlur: {
        'macos': '20px'
      }
    }
  },
  plugins: []
}
