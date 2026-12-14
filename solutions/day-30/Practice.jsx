import { useState } from "react";

function Hello({ name }) {
  return <h2>Hello {name}</h2>;
}

function Toggle() {
  const [on, setOn] = useState(false);
  return <button onClick={() => setOn(!on)}>{on ? "On" : "Off"}</button>;
}

function Counter() {
  const [n, setN] = useState(0);
  return (
    <div>
      <button onClick={() => setN(Math.max(0, n - 1))}>-</button> {n}{" "}
      <button onClick={() => setN(n + 1)}>+</button>
      <button onClick={() => setN(0)}>Reset</button>
    </div>
  );
}

export default function Practice() {
  return (
    <main>
      <Hello name="Asha" />
      <Toggle />
      <Counter />
    </main>
  );
}
