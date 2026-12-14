import { useEffect, useRef, useState } from "react";

// Basic: an event updates state
function Echo() {
  const [text, setText] = useState("");
  return (
    <div>
      <input value={text} onChange={(e) => setText(e.target.value)} />
      <p>{text}</p>
    </div>
  );
}

// Intermediate: an effect with cleanup
function Clock() {
  const [seconds, setSeconds] = useState(0);
  useEffect(() => {
    const id = setInterval(() => setSeconds((s) => s + 1), 1000);
    return () => clearInterval(id);
  }, []);
  return <p>{seconds} seconds</p>;
}

// Advanced: a custom hook and a ref
function useToggle() {
  const [on, setOn] = useState(false);
  return [on, () => setOn((v) => !v)];
}

function Search() {
  const [open, toggle] = useToggle();
  const box = useRef(null);
  useEffect(() => {
    if (open) box.current.focus();
  }, [open]);
  return (
    <div>
      <button onClick={toggle}>Search</button>
      {open && <input ref={box} />}
    </div>
  );
}

export default function Levels() {
  return (
    <main>
      <Echo />
      <Clock />
      <Search />
    </main>
  );
}
