import { useState } from "react";

function StudentCard({ name, course }) {
  return (
    <div>
      <h3>{name}</h3>
      <p>{course}</p>
    </div>
  );
}

export default function App() {
  const [likes, setLikes] = useState(0);

  return (
    <main>
      <StudentCard name="Asha" course="Full Stack" />
      <StudentCard name="Ravi" course="React" />
      <button onClick={() => setLikes(likes + 1)}>Likes: {likes}</button>
    </main>
  );
}
