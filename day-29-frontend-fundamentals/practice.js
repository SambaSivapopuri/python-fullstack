// Complete each function, then run: node practice.js

// Basic: return n times 2
function double(n) {
  throw new Error("TODO");
}

// Intermediate: return just the titles, using map
function titles(tasks) {
  throw new Error("TODO");
}

// Advanced: total of price * qty, using reduce
function total(cart) {
  throw new Error("TODO");
}

function check(name, test) {
  try { console.log(test() ? "PASS" : "FAIL", name); }
  catch (error) { console.log(error.message === "TODO" ? "TODO" : "FAIL", name); }
}
check("double", () => double(4) === 8);
check("titles", () => titles([{ title: "a" }, { title: "b" }]).join() === "a,b");
check("total", () => total([{ price: 10, qty: 2 }, { price: 5, qty: 1 }]) === 25 && total([]) === 0);
