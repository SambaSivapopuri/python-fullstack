import { useEffect, useState } from "react";

function Task({ task, onToggle }) {
  return (
    <li>
      <label>
        <input type="checkbox" checked={task.done} onChange={() => onToggle(task.id)} />
        {task.title}
      </label>
    </li>
  );
}

export default function App() {
  const [tasks, setTasks] = useState([
    { id: 1, title: "Learn hooks", done: false },
    { id: 2, title: "Practise", done: false },
  ]);
  const remaining = tasks.filter((t) => !t.done).length;

  useEffect(() => {
    document.title = `${remaining} left`;
  }, [remaining]);

  function toggle(id) {
    setTasks(tasks.map((t) => (t.id === id ? { ...t, done: !t.done } : t)));
  }

  return (
    <main>
      <ul>
        {tasks.map((t) => (
          <Task key={t.id} task={t} onToggle={toggle} />
        ))}
      </ul>
      {remaining === 0 ? <p>All done!</p> : <p>Keep going</p>}
    </main>
  );
}
