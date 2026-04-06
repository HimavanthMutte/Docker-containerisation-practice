const express = require('express');
const app = express();
const quotes = ['Life is short, use Docker.'];
app.get('/quote', (req, res) => res.json({ quote: quotes[0] }));
app.listen(3000, () => console.log('Listening'));