// Run: node levels.js
// Basic: variables and functions
const name = "Asha";
const greet = (who) => `Hello ${who}`;
console.log(greet(name));

// Intermediate: arrays and objects
const tasks = [{ title: "HTML", done: true }, { title: "CSS", done: false }];
console.log(tasks.filter((t) => !t.done).map((t) => t.title));

// Advanced: async / await
const wait = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
async function load() {
  await wait(100);
  return tasks.length;
}
load().then((count) => console.log("Loaded", count));
