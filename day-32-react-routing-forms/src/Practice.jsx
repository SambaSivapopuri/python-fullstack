import { useState } from "react";
import { BrowserRouter, Link, Route, Routes } from "react-router";

// Basic: make an About page and add a link and route for it below.

// Intermediate: a controlled email input that shows what is typed.
// Advanced: on submit, show "Invalid email" if there is no "@", otherwise "Saved".
function Signup() {
  return null; // TODO
}

export default function Practice() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Sign up</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Signup />} />
      </Routes>
    </BrowserRouter>
  );
}
