const express = require('express');
const path = require('path');
const app = express();

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

// Serve static files from "public"
app.use(express.static(path.join(__dirname, 'public')));

const students = [
  { id: 1, name: 'Aarav', branch: 'CSE' },
  { id: 2, name: 'Diya', branch: 'ECE' },
  { id: 3, name: 'Rohan', branch: 'IT' },
  { id: 4, name: 'Ananya', branch: 'CSE' }
];

// Home route -> Student table with alternating row colors & custom CSS (Exercises 1 & 4)
app.get('/', (req, res) => {
  res.render('students', { students });
});

// About route -> Course name & lecturer name variables (Exercise 2)
app.get('/about', (req, res) => {
  res.render('about', {
    courseName: 'Backend Development (Unit 1: Server-Side Rendering)',
    lecturerName: 'UPES SOCS Faculty'
  });
});

const PORT = 3000;
app.listen(PORT, () => {
  console.log(`Express EJS server running on http://localhost:${PORT}`);
});
