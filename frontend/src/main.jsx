import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css' // Main Style File for the React App
import App from './App.jsx'

/* Entry-Point of the React-App */


createRoot(document.getElementById('root')).render(
  <StrictMode>
    <App />
  </StrictMode>,
)
