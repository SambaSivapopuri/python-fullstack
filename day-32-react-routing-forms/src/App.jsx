import { useState } from "react";
import { BrowserRouter, Link, Route, Routes } from "react-router";

function Home() {
  return <h2>Home</h2>;
}

function Register() {
  const [name, setName] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(event) {
    event.preventDefault();
    if (name.trim().length < 3) {
      setMessage("Name needs at least 3 letters");
      return;
    }
    setMessage(`Registered ${name.trim()}`);
    setName("");
  }

  return (
    <form onSubmit={handleSubmit}>
      <input value={name} onChange={(e) => setName(e.target.value)} placeholder="Name" />
      <button>Register</button>
      <p>{message}</p>
    </form>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link> | <Link to="/register">Register</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/register" element={<Register />} />
      </Routes>
    </BrowserRouter>
  );
}
