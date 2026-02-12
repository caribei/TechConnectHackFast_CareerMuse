document.getElementById("btnSuggest").addEventListener("click", async () => {
  const role = document.getElementById("role").value;
  const res = await fetch(`/api/suggest?role=${encodeURIComponent(role)}`);
  const j = await res.json();
  const ul = document.getElementById("suggestions");
  ul.innerHTML = "";
  (j.skills || []).forEach(s => {
    const li = document.createElement("li");
    li.textContent = s;
    ul.appendChild(li);
  });
});

document.getElementById("btnPath").addEventListener("click", async () => {
  const skill = document.getElementById("skillInput").value;
  const level = document.getElementById("levelSelect").value;
  const res = await fetch(`/api/path?skill=${encodeURIComponent(skill)}&level=${encodeURIComponent(level)}`);
  const j = await res.json();
  const ul = document.getElementById("path");
  ul.innerHTML = "";
  (j.steps || []).forEach(s => {
    const li = document.createElement("li");
    li.textContent = `${s[0]}: ${s[1]}`;
    ul.appendChild(li);
  });
});
