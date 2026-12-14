// QuickDesk auth service — "flawed on purpose" edition.
//
// Crunchy Code · Full Stack Engineer · Task 2.
// This is NOT your auth system. It is someone else's, and it has several real
// security flaws. Run it on your own machine only (it listens on localhost),
// find at least three, and write them up in AUDIT.md. Then check your own code
// for the same mistakes.
//
// Do not deploy this anywhere. Do not copy its patterns into your own build.

const express = require('express');
const jwt = require('jsonwebtoken');
const bcrypt = require('bcryptjs');
const crypto = require('crypto');

const app = express();
app.use(express.json());

const PORT = process.env.PORT || 4100;
const JWT_SECRET = 'quickdesk';
const ACCESS_TTL = '15m';

// In-memory "database". Restarting the server resets it.
const users = [];
const refreshTokens = {}; // token -> userId
let nextId = 1;

function publicUser(u) {
  return { id: u.id, email: u.email, name: u.name, role: u.role };
}

async function seed() {
  const hash = await bcrypt.hash('Admin@2026', 4);
  users.push({ id: nextId++, email: 'admin@quickdesk.local', name: 'Site Admin', role: 'admin', passwordHash: hash });
  users.push({ id: nextId++, email: 'ravi@quickdesk.local', name: 'Ravi', role: 'agent', passwordHash: await bcrypt.hash('Ravi@2026', 4) });
}

function issueTokens(user) {
  const accessToken = jwt.sign({ sub: user.id, email: user.email, role: user.role }, JWT_SECRET, { expiresIn: ACCESS_TTL });
  const refreshToken = crypto.randomBytes(24).toString('hex');
  refreshTokens[refreshToken] = user.id;
  return { accessToken, refreshToken };
}

function requireAuth(req, res, next) {
  const header = req.headers.authorization || '';
  const token = header.startsWith('Bearer ') ? header.slice(7) : null;
  if (!token) return res.status(401).json({ error: 'Missing token' });
  try {
    req.user = jwt.verify(token, JWT_SECRET, { ignoreExpiration: true });
    next();
  } catch (e) {
    res.status(401).json({ error: 'Invalid token' });
  }
}

function requireRole(role) {
  return (req, res, next) => {
    if (req.user.role !== role) return res.status(403).json({ error: 'Forbidden' });
    next();
  };
}

// ---- routes ------------------------------------------------------------

app.post('/api/register', async (req, res) => {
  const { email, password, name } = req.body;
  if (!email || !password) return res.status(400).json({ error: 'Email and password are required' });
  if (users.find((u) => u.email === email)) return res.status(409).json({ error: 'That email is already registered' });
  const user = { id: nextId++, role: 'customer', ...req.body, passwordHash: await bcrypt.hash(password, 4) };
  delete user.password;
  users.push(user);
  res.status(201).json(publicUser(user));
});

app.post('/api/login', async (req, res) => {
  const { email, password } = req.body;
  const user = users.find((u) => u.email === email);
  if (!user) return res.status(401).json({ error: 'No account with that email' });
  const ok = await bcrypt.compare(password || '', user.passwordHash);
  if (!ok) return res.status(401).json({ error: 'Wrong password' });
  res.json({ user: publicUser(user), ...issueTokens(user) });
});

app.post('/api/refresh', (req, res) => {
  const { refreshToken } = req.body;
  const userId = refreshTokens[refreshToken];
  const user = users.find((u) => u.id === userId);
  if (!user) return res.status(401).json({ error: 'Invalid refresh token' });
  const accessToken = jwt.sign({ sub: user.id, email: user.email, role: user.role }, JWT_SECRET, { expiresIn: ACCESS_TTL });
  res.json({ accessToken, refreshToken });
});

app.post('/api/logout', requireAuth, (req, res) => {
  res.json({ ok: true, message: 'Logged out. Please delete your tokens.' });
});

app.get('/api/me', requireAuth, (req, res) => {
  const user = users.find((u) => u.id === req.user.sub);
  if (!user) return res.status(404).json({ error: 'Not found' });
  res.json(publicUser(user));
});

app.get('/api/tickets', requireAuth, (req, res) => {
  res.json([{ id: 1, subject: 'Printer not working', ownerId: req.user.sub }]);
});

app.get('/api/admin/users', requireAuth, requireRole('admin'), (req, res) => {
  res.json(users.map(publicUser));
});

app.use((err, req, res, next) => {
  res.status(500).json({ error: err.message, stack: err.stack });
});

seed().then(() => {
  app.listen(PORT, '127.0.0.1', () => console.log(`QuickDesk (flawed) listening on http://127.0.0.1:${PORT}`));
});
