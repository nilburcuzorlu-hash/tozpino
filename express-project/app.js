const express = require('express');
const fs = require('fs');
const path = require('path');
const app = express();
const PORT = 3000;

// JSON verileri kullanmak için
app.use(express.json());

// Public klasörünü sun
app.use(express.static('public'));

// Users JSON dosya yolu
const usersFile = path.join(__dirname, 'users.json');

// --- Routes ---

// Anasayfa
app.get('/', (req, res) => {
    res.sendFile(__dirname + '/public/index.html');
});

// Tüm kullanıcıları listele
app.get('/users', (req, res) => {
    const users = JSON.parse(fs.readFileSync(usersFile, 'utf8') || '[]');
    res.json(users);
});

// Yeni kullanıcı ekle
app.post('/users', (req, res) => {
    const users = JSON.parse(fs.readFileSync(usersFile, 'utf8') || '[]');
    users.push(req.body);
    fs.writeFileSync(usersFile, JSON.stringify(users, null, 2));
    res.json({ message: 'User added!', user: req.body });
});

// --- Sunucu başlat ---
app.listen(PORT, () => {
    console.log(`Server running at http://localhost:3000/`);
});
