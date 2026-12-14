import { useEffect, useState } from "react";

export default function Practice() {
  const [items, setItems] = useState(["Milk"]);
  const [text, setText] = useState("");

  function add(event) {
    event.preventDefault();
    // Basic: add the typed text to the list (ignore empty text), then clear the box.
  }

  function remove(index) {
    // Intermediate: remove the item at this position without changing the old array.
  }

  // Advanced: use useEffect to save items in localStorage whenever they change.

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
