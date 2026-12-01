# Lecture 08: Server-Side Rendering and Templating Engines

## Overview
Demonstrates Server-Side Rendering (SSR) and static asset serving using:
1. **Node.js + Express + EJS** (`express-ejs/`)
2. **Python + FastAPI + Jinja2** (`fastapi-jinja2/`)

## Lab Exercises Implemented
1. **Express Student Table with Alternating Row Colors:** Implemented in `express-ejs/views/students.ejs` using `.row-even` and `.row-odd` CSS classes.
2. **Express `/about` Route:** Implemented in `express-ejs/app.js` and `express-ejs/views/about.ejs` passing `courseName` and `lecturerName`.
3. **FastAPI Current Date & Time (`{{ now }}`):** Implemented in `fastapi-jinja2/main.py` and `fastapi-jinja2/templates/index.html`.
4. **Custom CSS Served via Express:** Served from `express-ejs/public/css/style.css` using `express.static`.
5. **FastAPI Static Image Serving:** Mounted `/static` via `StaticFiles` and rendered `/static/images/logo.png` in `index.html`.

## How to Run Locally
### Express + EJS
```bash
cd express-ejs
npm install
npm start
# Open http://localhost:3000 and http://localhost:3000/about
