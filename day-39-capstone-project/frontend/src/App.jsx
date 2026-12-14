import { useState } from "react";

async function api(path, { token, method = "GET", body } = {}) {
  const headers = {};
  if (body) headers["Content-Type"] = "application/json";
  if (token) headers.Authorization = `Bearer ${token}`;
  const response = await fetch(`/api${path}`, {
    method,
    headers,
    body: body && JSON.stringify(body),
  });
  const data = response.status === 204 ? null : await response.json().catch(() => null);
  if (!response.ok) throw new Error(data?.error ?? "Request failed");
  return data;
}

export default function App() {
  const [form, setForm] = useState({ username: "", password: "" });
  const [token, setToken] = useState("");
  const [tasks, setTasks] = useState([]);
  const [title, setTitle] = useState("");
  const [message, setMessage] = useState("");

  // Runs an action and shows any error on screen.
  async function run(action) {
    setMessage("");
    try {
      await action();
    } catch (error) {
      setMessage(error.message);
    }
  }

  const login = () =>
    run(async () => {
      const data = await api("/login", { method: "POST", body: form });
      setTasks(await api("/tasks", { token: data.token }));
      setToken(data.token);
    });

  const register = () =>
    run(async () => {
      await api("/register", { method: "POST", body: form });
      setMessage("Registered. Now log in.");
    });

  const addTask = (event) => {
    event.preventDefault();
    run(async () => {
      const task = await api("/tasks", { token, method: "POST", body: { title } });
      setTasks((current) => [...current, task]);
      setTitle("");
    });
  };

  const toggle = (task) =>
    run(async () => {
      const updated = await api(`/tasks/${task.id}`, {
        token,
        method: "PATCH",
        body: { done: !task.done },
      });
      setTasks((current) => current.map((t) => (t.id === task.id ? updated : t)));
    });

  const remove = (id) =>
    run(async () => {
      await api(`/tasks/${id}`, { token, method: "DELETE" });
      setTasks((current) => current.filter((t) => t.id !== id));
    });

  if (!token) {
    return (
      <main>
        <h1>Student Task Manager</h1>
        <form
          onSubmit={(e) => {
            e.preventDefault();
            login();
          }}
        >
          <input
            placeholder="Username"
            value={form.username}
            onChange={(e) => setForm({ ...form, username: e.target.value })}
          />
          <input
            type="password"
            placeholder="Password (8+ characters)"
            value={form.password}
            onChange={(e) => setForm({ ...form, password: e.target.value })}
          />
          <button>Login</button>
          <button type="button" onClick={register}>Register</button>
        </form>
        <p role="alert">{message}</p>
      </main>
    );
  }

  return (
    <main>
      <h1>My Tasks</h1>
      <button onClick={() => { setToken(""); setTasks([]); }}>Logout</button>
      <form onSubmit={addTask}>
        <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="New task" />
        <button>Add</button>
      </form>
      <p role="alert">{message}</p>
      <ul>
        {tasks.map((task) => (
          <li key={task.id}>
            <label>
              <input type="checkbox" checked={task.done} onChange={() => toggle(task)} />
              {task.title}
            </label>
            <button onClick={() => remove(task.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
