const express = require('express');
const app = express();
const PORT = 3000;

// JSON body parser
app.use(express.json());

// GET endpoint
app.get('/', (req, res) => {
    res.send('Hello World from Express!');
});

// POST endpoint
app.post('/data', (req, res) => {
    console.log(req.body);
    res.json({ message: 'Data received!', data: req.body });
});

// Server başlat
app.listen(PORT, () => {
    console.log(`Server running at http://localhost:${PORT}/`);
});
