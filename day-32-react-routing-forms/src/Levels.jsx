import { useState } from "react";
import { BrowserRouter, Link, Route, Routes, useNavigate, useParams } from "react-router";

// Basic: a page with links
function Home() {
  return <Link to="/students/1">Open student 1</Link>;
}

// Intermediate: a value from the URL
function Student() {
  const { id } = useParams();
  return <h2>Student {id}</h2>;
}

// Advanced: one form state object, then move to another page from code
function Join() {
  const [form, setForm] = useState({ id: "" });
  const navigate = useNavigate();
  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        if (form.id) navigate(`/students/${form.id}`);
      }}
    >
      <input value={form.id} onChange={(e) => setForm({ ...form, id: e.target.value })} />
      <button>Go</button>
    </form>
  );
}

export default function Levels() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link> | <Link to="/join">Find</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/students/:id" element={<Student />} />
        <Route path="/join" element={<Join />} />
      </Routes>
    </BrowserRouter>
  );
}
