// quote-service: returns a random quote. Listens on $PORT (default 3000).
const express = require("express");
const os = require("os");

const app = express();
const PORT = process.env.PORT || 3000;
const QUOTES = [
  "Simplicity is prerequisite for reliability.",
  "Make it work, make it right, make it fast.",
  "Everything fails, all the time.",
  "The cloud is just someone else's computer.",
];

app.get("/", (req, res) => {
  res.json({
    service: "quote-service",
    message: process.env.APP_MESSAGE || "not set",
    node_env: process.env.NODE_ENV || null,
    user: os.userInfo().username,
    cwd: process.cwd(),
    hostname: os.hostname(),
  });
});

app.get("/quote", (req, res) => {
  res.json({ quote: QUOTES[Math.floor(Math.random() * QUOTES.length)] });
});

app.get("/health", (req, res) => res.json({ status: "ok" }));

app.listen(PORT, "0.0.0.0", () => console.log(`quote-service listening on ${PORT}`));
