import { useState } from "react";

// Basic: a component
function Title() {
  return <h2>My Class</h2>;
}

// Intermediate: props and lists
function Students({ names }) {
  return <ul>{names.map((n) => <li key={n}>{n}</li>)}</ul>;
}

// Advanced: state shared by two children (lift state up)
function Buttons({ count, onChange }) {
  return <button onClick={() => onChange(count + 1)}>Add</button>;
}

export default function Levels() {
  const [count, setCount] = useState(0);
  return (
    <main>
      <Title />
      <Students names={["Asha", "Ravi"]} />
      <Buttons count={count} onChange={setCount} />
      <p>Count: {count}</p>
    </main>
  );
}
