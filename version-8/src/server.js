// countdown-api: days left until upcoming events. Listens on port 3500.
const express = require("express");
const os = require("os");

const app = express();
const EVENTS = { "new-year": "2027-01-01", "final-exams": "2027-01-17", "summer": "2027-06-21" };

app.get("/", (req, res) => {
  res.json({ service: "countdown-api", message: process.env.APP_MESSAGE || "not set", uid: process.getuid(), cwd: process.cwd(), hostname: os.hostname() });
});
app.get("/countdown/:event", (req, res) => {
  const date = EVENTS[req.params.event];
  if (!date) return res.status(404).json({ error: "unknown event", events: Object.keys(EVENTS) });
  const days = Math.ceil((new Date(date) - new Date()) / 86400000);
  res.json({ event: req.params.event, date, days_left: days });
});
app.get("/health", (req, res) => res.json({ status: "ok" }));

app.listen(3500, "0.0.0.0", () => console.log("countdown-api listening on 3500"));
