// Shared by profile.html and contact.html. Needs nav.js loaded first.
const KEY = "profileData";

// EDIT YOUR REAL DETAILS HERE (one place for all profile pages)
const defaults = {
    name: "Your Full Name", studentId: "2025-1241-151",
    section: "Your Section", course: "Your Course", subject: "Your Subject",
    motto: "Write your favorite saying or motto here.", photo: "",
    location: "", birthday: "", gender: "", phone: "", email: "",
    aboutMe: "Write a little about yourself here."
};

const forms = {
    profile: { title: "Edit profile", fields: [
        { key: "name", label: "Name", type: "text" },
        { key: "studentId", label: "Student ID", type: "text" },
        { key: "photo", label: "Profile picture", type: "file" }
    ]},
    personalInfo: { title: "Edit personal info", fields: [
        { key: "section", label: "Section", type: "text" },
        { key: "course", label: "Course", type: "text" },
        { key: "subject", label: "Subject", type: "text" },
        { key: "location", label: "Location", type: "text" },
        { key: "birthday", label: "Birthday", type: "date" },
        { key: "gender", label: "Gender", type: "select", options: ["Male", "Female", "Non-binary", "Prefer not to say"] }
    ]},
    aboutMe: { title: "Edit about me", fields: [{ key: "aboutMe", label: "About me", type: "textarea" }]},
    motto: { title: "Edit motto", fields: [{ key: "motto", label: "Motto", type: "textarea" }]},
    contact: { title: "Edit contact info", fields: [
        { key: "phone", label: "Phone number", type: "tel" },
        { key: "email", label: "Email", type: "email" }
    ]}
};

const $ = id => document.getElementById(id);
let data = load();
let activeForm = null;

function load() {
    try { return { ...defaults, ...JSON.parse(localStorage.getItem(KEY) || "{}") }; }
    catch (e) { return { ...defaults }; }
}
function save(next) {
    try { localStorage.setItem(KEY, JSON.stringify(next)); return true; }
    catch (e) { alert("Could not save. Try a smaller picture."); return false; }
}
function formatDate(s) {
    if (!s) return "";
    const [y, m, d] = s.split("-").map(Number);
    return new Date(y, m - 1, d).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric" });
}
// Fill an element if this page has it
function setText(id, value, optional) {
    const el = $(id);
    if (!el) return;
    if (!optional || value) { el.textContent = value; el.classList.remove("empty"); }
    else { el.textContent = "Not set"; el.classList.add("empty"); }
}

function render() {
    setText("outName", data.name);
    setText("menuName", data.name);
    setText("outStudentId", data.studentId);
    setText("outSection", data.section);
    setText("outCourse", data.course);
    setText("outSubject", data.subject);
    if ($("outMotto")) $("outMotto").textContent = "\u201C" + data.motto + "\u201D";
    setText("outLocation", data.location, true);
    setText("outBirthday", formatDate(data.birthday), true);
    setText("outGender", data.gender, true);
    setText("outPhone", data.phone, true);
    setText("outEmail", data.email, true);
    setText("outAboutMe", data.aboutMe, true);
    document.querySelectorAll(".pic").forEach(img => { img.src = data.photo || DEFAULT_PHOTO; });
}

// Shrink the chosen picture so it fits in browser storage
function readPhoto(file) {
    return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onerror = reject;
        reader.onload = () => {
            const img = new Image();
            img.onerror = reject;
            img.onload = () => {
                const max = 800, scale = Math.min(1, max / Math.max(img.width, img.height));
                const c = document.createElement("canvas");
                c.width = Math.round(img.width * scale);
                c.height = Math.round(img.height * scale);
                c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
                resolve(c.toDataURL("image/jpeg", 0.85));
            };
            img.src = reader.result;
        };
        reader.readAsDataURL(file);
    });
}

function openEdit(name) {
    activeForm = forms[name];
    $("editTitle").textContent = activeForm.title;
    const box = $("editFields");
    box.innerHTML = "";
    const today = new Date().toISOString().slice(0, 10);

    activeForm.fields.forEach(f => {
        const label = document.createElement("label");
        label.textContent = f.label;
        let el;
        if (f.type === "select") {
            el = document.createElement("select");
            ["", ...f.options].forEach(o => {
                const op = document.createElement("option");
                op.value = o; op.textContent = o || "Select";
                el.appendChild(op);
            });
        } else if (f.type === "textarea") {
            el = document.createElement("textarea"); el.rows = 3;
        } else {
            el = document.createElement("input");
            el.type = f.type;
            if (f.type === "file") el.accept = "image/*";
            if (f.type === "date") el.max = today;
        }
        el.name = f.key;
        if (f.type !== "file") el.value = data[f.key] || "";

        if (f.key === "phone") {            // digits only
            el.inputMode = "numeric"; el.maxLength = 15; el.pattern = "[0-9]*"; el.title = "Numbers only";
            el.addEventListener("input", () => { el.value = el.value.replace(/\D/g, ""); });
        }
        if (f.key === "email") {            // name@example.com
            el.pattern = "[^@\\s]+@[^@\\s]+\\.[^@\\s]+";
            el.title = "Enter a valid email, like name@example.com";
        }
        label.appendChild(el);
        box.appendChild(label);
    });
    setMenu(false);
    $("editDialog").showModal();
}
document.querySelectorAll("[data-form]").forEach(btn => {
    btn.addEventListener("click", () => openEdit(btn.dataset.form));
});
$("cancelBtn").onclick = () => $("editDialog").close();

$("editForm").addEventListener("submit", async e => {
    e.preventDefault();
    const next = { ...data };
    for (const f of activeForm.fields) {
        const el = $("editForm").elements[f.key];
        if (f.type === "file") {
            if (el.files[0]) {
                try { next.photo = await readPhoto(el.files[0]); }
                catch (err) { alert("That file could not be read as an image."); return; }
            }
        } else {
            next[f.key] = el.value.trim() || defaults[f.key];
        }
    }
    if (save(next)) { data = next; render(); $("editDialog").close(); }
});

// Zoom
function openZoom() { $("zoomImg").src = $("photo").src; $("zoom").classList.add("open"); }
function closeZoom() { $("zoom").classList.remove("open"); }
$("photo").onclick = openZoom;
$("photo").onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openZoom(); } };
$("zoom").onclick = closeZoom;
document.addEventListener("keydown", e => { if (e.key === "Escape") closeZoom(); });

render();