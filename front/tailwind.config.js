/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#2d5016',
        light: '#f0f5f0',
        dark: '#1a3009'
      }
    },
  },
  plugins: [],
}