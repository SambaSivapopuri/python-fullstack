# Day 29: HTML5, CSS3, Responsive Design and JavaScript

## The three layers
| Layer | Job | House example |
|---|---|---|
| HTML | structure | walls and rooms |
| CSS | appearance | paint and furniture |
| JavaScript | behaviour | switches and doors |

**Responsive design** means the page fits phones and laptops. Use flexible layouts and media queries.

### JavaScript you need for React
```js
const name = "Asha";                     // cannot be reassigned
let count = 0;                           // can change
const double = (n) => n * 2;             // arrow function
const { id, title } = task;              // destructuring
const copy = [...tasks, newTask];        // spread
tasks.map((t) => t.title);               // transform a list
const data = await response.json();      // wait for a result
```

## Run
Open `index.html` in a browser.

## Practice
1. Add a delete button for each item.
2. Stack the form vertically on small screens.

## Basic to advanced
1. **Learn:** run `node levels.js` and read [levels.js](levels.js).
2. **Practice:** complete [practice.js](practice.js), then run `node practice.js` until every line says PASS.
