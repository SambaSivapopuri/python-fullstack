import { useEffect, useState } from "react";

export default function Practice() {
  const [items, setItems] = useState(() => JSON.parse(localStorage.getItem("items")) ?? ["Milk"]);
  const [text, setText] = useState("");

  function add(event) {
    event.preventDefault();
    if (!text.trim()) return;
    setItems([...items, text.trim()]);
    setText("");
  }

  function remove(index) {
    setItems(items.filter((_, i) => i !== index));
  }

  useEffect(() => {
    localStorage.setItem("items", JSON.stringify(items));
  }, [items]);

  return (
    <main>
      <form onSubmit={add}>
        <input value={text} onChange={(e) => setText(e.target.value)} />
        <button>Add</button>
      </form>
      <ul>
        {items.map((item, i) => (
          <li key={i}>
            {item} <button onClick={() => remove(i)}>x</button>
          </li>
        ))}
      </ul>
    </main>
  );
}
