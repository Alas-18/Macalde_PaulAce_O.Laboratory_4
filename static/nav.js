// Shared by every page: profile picture + name in the nav bar, and the account menu.
const DEFAULT_PHOTO = "data:image/svg+xml;utf8," + encodeURIComponent(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 160"><rect width="160" height="160" fill="#cfd8d6"/>' +
    '<circle cx="80" cy="62" r="28" fill="#8fa3a0"/><ellipse cx="80" cy="140" rx="48" ry="38" fill="#8fa3a0"/></svg>');

let navData = {};
try { navData = JSON.parse(localStorage.getItem("profileData") || "{}"); } catch (e) { navData = {}; }
document.querySelectorAll(".pic").forEach(img => { img.src = navData.photo || DEFAULT_PHOTO; });
document.getElementById("menuName").textContent = navData.name || "Your Full Name";

const avatarBtn = document.getElementById("avatarBtn");
const menu = document.getElementById("menu");
function setMenu(open) {
    menu.classList.toggle("open", open);
    avatarBtn.setAttribute("aria-expanded", open);
}
avatarBtn.onclick = e => { e.stopPropagation(); setMenu(!menu.classList.contains("open")); };
document.addEventListener("click", e => { if (!menu.contains(e.target) && e.target !== avatarBtn) setMenu(false); });
menu.querySelectorAll("a").forEach(a => a.addEventListener("click", () => setMenu(false)));
document.addEventListener("keydown", e => { if (e.key === "Escape") setMenu(false); });
