import { useState } from "react";
import { BrowserRouter, Link, Route, Routes } from "react-router";

function About() {
  return <h2>About</h2>;
}

function Signup() {
  const [email, setEmail] = useState("");
  const [message, setMessage] = useState("");
  return (
    <form
      noValidate
      onSubmit={(e) => {
        e.preventDefault();
        setMessage(email.includes("@") ? "Saved" : "Invalid email");
      }}
    >
      <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} />
      <button>Save</button>
      <p>Typed: {email}</p>
      <p>{message}</p>
    </form>
  );
}

export default function Practice() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Sign up</Link> | <Link to="/about">About</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Signup />} />
        <Route path="/about" element={<About />} />
      </Routes>
    </BrowserRouter>
  );
}
