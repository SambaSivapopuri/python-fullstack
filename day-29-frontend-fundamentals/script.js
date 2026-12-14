const form = document.querySelector("#form");
const input = document.querySelector("#task");
const list = document.querySelector("#list");

form.addEventListener("submit", (event) => {
  event.preventDefault();               // stop the page reloading
  const item = document.createElement("li");
  item.textContent = input.value;       // textContent is safe from HTML injection
  list.appendChild(item);
  form.reset();
});
