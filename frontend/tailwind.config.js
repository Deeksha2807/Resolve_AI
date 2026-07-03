/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#f5f7ff',
          100: '#ebedff',
          200: '#dde0ff',
          300: '#c5c9ff',
          400: '#a3a6ff',
          500: '#7d7eff',
          600: '#635eff',
          700: '#514ae0',
          800: '#413cb6',
          900: '#373491',
          950: '#211e54',
        },
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
