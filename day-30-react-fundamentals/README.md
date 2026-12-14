# Day 30: React: Components, JSX, Props, State

## Explanation
**React** builds screens from **components**, like Lego blocks.

| Term | Meaning |
|---|---|
| Component | a function that returns UI |
| JSX | HTML-like code inside JavaScript |
| Props | data passed **into** a component (read only) |
| State | data a component **remembers**; changing it redraws the screen |

JSX rules: return one parent element, use `className`, put JavaScript in `{ }`.

## Create a project
```
npm create vite@latest my-app -- --template react
cd my-app
npm install
npm run dev
```
Replace `src/App.jsx` with [src/App.jsx](src/App.jsx).

### Project structure
```
index.html     the single web page
src/main.jsx   starts React
src/App.jsx    top component
package.json   packages and scripts
```

## Practice
1. Add a "decrease" button that never goes below zero.
2. Create a `ProfileCard` component with name and photo props.

## Basic to advanced
1. **Learn:** copy [src/Levels.jsx](src/Levels.jsx) over `App.jsx` in your Vite project and study the three levels.
2. **Practice:** copy [src/Practice.jsx](src/Practice.jsx) over `App.jsx`, complete each task and test it in the browser.
