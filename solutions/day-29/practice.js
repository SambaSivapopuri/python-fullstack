// Answers for Day 29
const double = (n) => n * 2;
const titles = (tasks) => tasks.map((t) => t.title);
const total = (cart) => cart.reduce((sum, i) => sum + i.price * i.qty, 0);

function check(name, test) {
  try { console.log(test() ? "PASS" : "FAIL", name); }
  catch (error) { console.log(error.message === "TODO" ? "TODO" : "FAIL", name); }
}
check("double", () => double(4) === 8);
check("titles", () => titles([{ title: "a" }, { title: "b" }]).join() === "a,b");
check("total", () => total([{ price: 10, qty: 2 }, { price: 5, qty: 1 }]) === 25 && total([]) === 0);
