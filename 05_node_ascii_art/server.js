const express = require('express');
const figlet = require('figlet');
const app = express();
app.get('/ascii', (req, res) => {
    figlet(req.query.text || 'Docker', (err, data) => res.send(`<pre>${data}</pre>`));
});
app.listen(3000, () => console.log('Listening'));