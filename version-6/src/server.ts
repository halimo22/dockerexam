// todo-ts: an in-memory to-do list written in TypeScript. Listens on port 4000.
import express from "express";
import os from "os";

interface Todo { id: number; title: string; done: boolean }

const app = express();
app.use(express.json());
const todos: Todo[] = [{ id: 1, title: "Fix the Dockerfile", done: false }];

app.get("/", (_req, res) => {
  res.json({ service: "todo-ts", message: process.env.APP_MESSAGE || "not set", user: os.userInfo().username, cwd: process.cwd(), hostname: os.hostname() });
});
app.get("/todos", (_req, res) => { res.json(todos); });
app.post("/todos", (req, res) => {
  const todo: Todo = { id: todos.length + 1, title: String(req.body?.title ?? ""), done: false };
  todos.push(todo);
  res.status(201).json(todo);
});
app.get("/health", (_req, res) => { res.json({ status: "ok" }); });

app.listen(4000, "0.0.0.0", () => console.log("todo-ts listening on 4000"));
