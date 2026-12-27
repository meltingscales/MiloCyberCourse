// Tooltips and Mermaid diagrams for the course website. Without JavaScript the pages still work:
// links keep their plain title text, and a diagram shows as its Mermaid source.
(() => {
  "use strict";

  // --- Tooltips: build_site.py puts the explanation in each link's title.
  // Shown on mouse hover, keyboard focus, or a first tap (a second tap follows the link). Escape closes it.
  const tip = document.createElement("div");
  tip.id = "tip";
  tip.setAttribute("role", "tooltip");
  tip.hidden = true;
  document.body.append(tip);
  let current = null;
  let lastPointer = "mouse";

  function show(link) {
    if (current === link) return;
    hide();
    current = link;
    tip.textContent = link.dataset.tip;
    tip.hidden = false;
    link.setAttribute("aria-describedby", "tip");
    const box = link.getClientRects()[0];
    const maxLeft = document.documentElement.clientWidth - tip.offsetWidth - 8;
    tip.style.left = `${Math.max(8, Math.min(box.left, maxLeft)) + scrollX}px`;
    const below = box.bottom + tip.offsetHeight + 8 <= innerHeight;
    tip.style.top = `${(below ? box.bottom + 4 : box.top - tip.offsetHeight - 4) + scrollY}px`;
  }

  function hide() {
    current?.removeAttribute("aria-describedby");
    current = null;
    tip.hidden = true;
  }

  document.addEventListener("pointerdown", (e) => {
    lastPointer = e.pointerType;
    if (current && !current.contains(e.target)) hide();
  }, true);
  document.addEventListener("keydown", (e) => {
    lastPointer = "keyboard";
    if (e.key === "Escape") hide();
  });

  for (const link of document.querySelectorAll(".content main a[title]")) {
    link.dataset.tip = link.title;
    link.removeAttribute("title"); // or the browser would show its own tooltip too
    link.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") show(link); });
    link.addEventListener("pointerleave", (e) => { if (e.pointerType === "mouse") hide(); });
    link.addEventListener("focus", () => { if (lastPointer === "keyboard") show(link); });
    link.addEventListener("blur", hide);
    link.addEventListener("click", (e) => {
      if (lastPointer === "touch" && current !== link) {
        e.preventDefault();
        show(link);
      }
    });
  }

  // --- Diagrams: only pages with a ```mermaid block download Mermaid. The hash pins the exact file.
  const diagrams = document.querySelectorAll("code.language-mermaid");
  if (!diagrams.length) return;
  const script = document.createElement("script");
  script.src = "https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.min.js";
  script.integrity = "sha384-TxQHtmX41zT7+Usuq2Lc2q3Scx8O5jnvSSzQp9Gc4i6ikEsihcZ8gi3eLehP3b5F";
  script.crossOrigin = "anonymous";
  script.onload = async () => {
    const dark = /\b(navy|coal|ayu)\b/.test(document.documentElement.className);
    mermaid.initialize({ startOnLoad: false, securityLevel: "strict", theme: dark ? "dark" : "default" });
    for (const [i, code] of diagrams.entries()) {
      try {
        const { svg } = await mermaid.render(`diagram-${i}`, code.textContent);
        const figure = document.createElement("div");
        figure.className = "mermaid";
        figure.innerHTML = svg;
        code.closest("pre").replaceWith(figure);
      } catch (error) {
        console.error("Mermaid diagram failed; showing its source instead", error);
      }
    }
  };
  document.head.append(script);
})();
