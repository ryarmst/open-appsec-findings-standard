"use strict";

// The list: every finding is already on the page, so searching only hides and reorders rows.
const filters = document.getElementById("filters");
if (filters) {
  const search = document.getElementById("q");
  const selects = [...filters.querySelectorAll("select")];
  const body = document.getElementById("findings");
  const count = document.getElementById("count");
  const rows = [...body.rows].map((row) => ({
    row,
    name: row.dataset.name.toLowerCase(),
    rest: `${row.dataset.codes} ${row.querySelector(".summary").textContent}`.toLowerCase(),
  }));

  // Where every word was found: 0 in the name, 1 in the codes or summary, 2 in the full text.
  const rank = (entry, words) => {
    const texts = [entry.name, `${entry.name} ${entry.rest}`];
    texts.push(`${texts[1]} ${entry.row.dataset.text}`);
    return texts.findIndex((text) => words.every((word) => text.includes(word)));
  };

  const update = () => {
    const words = search.value.toLowerCase().split(/\s+/).filter(Boolean);
    const groups = [[], [], []];
    for (const entry of rows) {
      const matches = selects.every(
        (select) => !select.value || entry.row.dataset[select.id].split(" ").includes(select.value)
      );
      const group = matches ? rank(entry, words) : -1;
      entry.row.hidden = true;
      if (group >= 0) groups[group].push(entry.row);
    }
    // A mention in the full text says little, so show those only if nothing else matches.
    const mentions = !groups[0].length && !groups[1].length;
    const shown = mentions ? groups[2] : [...groups[0], ...groups[1]];
    for (const row of shown) row.hidden = false;
    body.append(...shown);
    const found = `${shown.length} finding${shown.length === 1 ? "" : "s"}`;
    if (!shown.length) count.textContent = "No findings match. Try fewer words, or clear the filters.";
    else count.textContent = mentions ? `${found} with these words in the text` : found;
    const query = new URLSearchParams();
    for (const field of [search, ...selects]) if (field.value) query.set(field.id, field.value);
    history.replaceState(null, "", query.size ? `?${query}` : location.pathname);
  };

  const query = new URLSearchParams(location.search);
  for (const field of [search, ...selects]) field.value = query.get(field.id) ?? "";
  // A filter from an old link may no longer exist.
  for (const select of selects) if (select.selectedIndex < 0) select.value = "";
  filters.addEventListener("input", update);
  filters.addEventListener("submit", (event) => event.preventDefault());
  document.getElementById("clear").addEventListener("click", () => {
    for (const field of [search, ...selects]) field.value = "";
    update();
    search.focus();
  });
  filters.hidden = false;
  update();
}

// A finding: copy one section, or all of them with their headings.
const copies = document.getElementById("copies");
if (copies) {
  const { title, parts } = JSON.parse(copies.textContent);
  const format = document.getElementById("format");
  const copied = document.getElementById("copied");
  const escape = (text) =>
    text.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;");

  const content = (key) => {
    if (key) {
      const { html, markdown } = parts[key];
      return { html, markdown };
    }
    const all = Object.values(parts);
    return {
      html:
        `<h1>${escape(title)}</h1>\n` +
        all.map((part) => `<h2>${escape(part.title)}</h2>\n${part.html}`).join(""),
      markdown:
        `# ${title}\n\n` + all.map((part) => `## ${part.title}\n\n${part.markdown}`).join("\n\n"),
    };
  };

  const copy = async (key) => {
    const { html, markdown } = content(key);
    const choice = format.querySelector("input:checked").value;
    const name = key ? parts[key].title : "All sections";
    try {
      if (choice === "formatted") {
        // Editors without formatting get the Markdown.
        await navigator.clipboard.write([
          new ClipboardItem({
            "text/html": new Blob([html], { type: "text/html" }),
            "text/plain": new Blob([markdown], { type: "text/plain" }),
          }),
        ]);
      } else {
        await navigator.clipboard.writeText(choice === "html" ? html : markdown);
      }
      return `${name} copied.`;
    } catch {
      return "The browser did not allow copying. Select the text and copy it instead.";
    }
  };

  let timer;
  for (const button of document.querySelectorAll("[data-copy]")) {
    const label = button.textContent;
    button.addEventListener("click", async () => {
      copied.textContent = await copy(button.dataset.copy);
      button.textContent = copied.textContent.endsWith("copied.") ? "Copied" : "Not copied";
      clearTimeout(timer);
      timer = setTimeout(() => (copied.textContent = ""), 4000);
      setTimeout(() => (button.textContent = label), 1500);
    });
    button.hidden = false;
  }

  // Remember the format, because a tester uses the same editor for every finding.
  try {
    const saved = format.querySelector(`input[value="${localStorage.getItem("format")}"]`);
    if (saved) saved.checked = true;
    format.addEventListener("change", (event) => localStorage.setItem("format", event.target.value));
  } catch {
    // Storage can be turned off. The choice then lasts for this page.
  }
  format.hidden = false;
}
