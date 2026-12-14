# Day 31: Events, Hooks, Conditional Rendering, Communication

## Explanation
- **Events:** `onClick`, `onChange`, `onSubmit`.
- **Hooks:** functions starting with `use`. `useState` remembers; `useEffect` synchronises with something outside React (title, server, timer).
- **Conditional rendering:** `{done && <p>Well done</p>}` or `{ok ? <A /> : <B />}`
- **Communication:** data goes **down** through props. Messages go **up** through functions passed as props.

Never change state directly. Make a new array: `setTasks(tasks.map(...))`.
Give list items a stable `key`.

## Run
Put [src/App.jsx](src/App.jsx) into the Vite project from Day 30.

## Practice
1. Add a delete button.
2. Show "3 tasks left".

## Basic to advanced
1. **Learn:** copy [src/Levels.jsx](src/Levels.jsx) over `App.jsx` in your Vite project and study the three levels.
2. **Practice:** copy [src/Practice.jsx](src/Practice.jsx) over `App.jsx`, complete each task and test it in the browser.
