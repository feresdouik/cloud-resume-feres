const express = require('express');
const Database = require('better-sqlite3');

const app = express();
const db = new Database('/opt/cloud-resume-api/visitors.db');

db.exec(`
  CREATE TABLE IF NOT EXISTS visits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    visited_at DATETIME DEFAULT CURRENT_TIMESTAMP
  )
`);

app.use(express.json());

app.post('/api/visits', (req, res) => {
  db.prepare('INSERT INTO visits DEFAULT VALUES').run();

  const result = db.prepare('SELECT COUNT(*) AS total FROM visits').get();

  res.json({ visits: result.total });
});

app.get('/api/visits', (req, res) => {
  const result = db.prepare('SELECT COUNT(*) AS total FROM visits').get();
  res.json({ visits: result.total });
});

app.listen(3000, '127.0.0.1', () => {
  console.log('Visitor API running on port 3000');
});
