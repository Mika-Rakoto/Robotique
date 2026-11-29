// Découpe chaque <section> de #src en pages de 960 x 720 px (les « diapos de complément »).
// Les blocs trop longs sont coupés par unité : éléments de liste, lignes de tableau, lignes de code.
(function () {
  const out = document.getElementById("out");
  const HEAD = /^H[1-6]$/;
  const fits = (body) => body.scrollHeight <= body.clientHeight + 1;

  function fitTitle(span) {
    let size = 22;
    span.style.fontSize = size + "px";
    while (span.scrollWidth > 736 && size > 13) { size -= 0.5; span.style.fontSize = size + "px"; }
  }

  function newSlide(sec, cont) {
    const s = document.createElement("div");
    s.className = "slide";
    s.dataset.after = sec.dataset.after;
    s.innerHTML =
      '<div class="kicker"><b>Complément</b><i></i></div><div class="bar"><span></span></div>' +
      '<div class="why"></div><div class="body"></div><div class="num"></div>';
    s.querySelector(".kicker i").textContent = sec.dataset.kicker;
    s.querySelector(".bar span").textContent = sec.dataset.title + (cont ? " (suite)" : "");
    if (!cont && sec.dataset.why) s.querySelector(".why").textContent = sec.dataset.why;
    out.appendChild(s);
    fitTitle(s.querySelector(".bar span"));
    const body = s.querySelector(".body");
    if (!cont && sec.dataset.why) body.style.top = "164px";
    return { el: s, body };
  }

  // Unités de découpage d'un bloc
  function unitsOf(n) {
    if (n.tagName === "UL" || n.tagName === "OL") return [...n.children];
    if (n.tagName === "TABLE") return [...n.tBodies[0].rows];
    if (n.tagName === "PRE") return n.textContent.replace(/\n$/, "").split("\n");
    return null;
  }
  function partial(n, units, a, b) {      // éléments [a, b[ du bloc n
    const c = n.cloneNode(false);
    if (n.tagName === "UL" || n.tagName === "OL") {
      if (n.tagName === "OL") c.start = (n.start || 1) + a;
      units.slice(a, b).forEach((u) => c.appendChild(u.cloneNode(true)));
    } else if (n.tagName === "TABLE") {
      if (n.tHead) c.appendChild(n.tHead.cloneNode(true));
      const tb = document.createElement("tbody");
      units.slice(a, b).forEach((u) => tb.appendChild(u.cloneNode(true)));
      c.appendChild(tb);
    } else {                               // PRE
      const code = document.createElement("code");
      code.textContent = units.slice(a, b).join("\n");
      c.appendChild(code);
    }
    return c;
  }

  function shrinkToFit(node, body) {
    // dernier recours : bloc indivisible plus grand qu'une page
    let z = 1;
    while (!fits(body) && z > 0.45) { z -= 0.05; node.style.zoom = z; }
  }

  function paginate(sec) {
    const nodes = [...sec.children];
    let cur = newSlide(sec, false);
    const slides = [cur];
    const nextSlide = () => {
      // ne pas laisser un titre orphelin en bas de page
      const prev = cur;
      cur = newSlide(sec, true);
      slides.push(cur);
      const last = prev.body.lastElementChild;
      if (last && HEAD.test(last.tagName) && prev.body.children.length > 1) cur.body.appendChild(last);
    };
    let queue = nodes;
    while (queue.length) {
      const n = queue.shift();
      cur.body.appendChild(n);
      if (fits(cur.body)) continue;
      cur.body.removeChild(n);
      const units = unitsOf(n);
      if (units && units.length > 1) {
        let k = 0;
        for (let i = 1; i <= units.length; i++) {
          const p = partial(n, units, 0, i);
          cur.body.appendChild(p);
          const ok = fits(cur.body);
          cur.body.removeChild(p);
          if (!ok) break;
          k = i;
        }
        if (k > 0 && k < units.length) {
          cur.body.appendChild(partial(n, units, 0, k));
          queue.unshift(partial(n, units, k, units.length));
          nextSlide();
          continue;
        }
        if (k === units.length) { cur.body.appendChild(n); continue; }
      }
      if (cur.body.children.length === 0) {   // seul sur une page vide : on réduit
        cur.body.appendChild(n);
        shrinkToFit(n, cur.body);
        continue;
      }
      nextSlide();
      queue.unshift(n);
    }
    slides.forEach((s, i) => {
      if (slides.length > 1) s.el.querySelector(".num").textContent = (i + 1) + " / " + slides.length;
    });
  }

  const run = () => {
    document.querySelectorAll("#src > section").forEach(paginate);
    window.__done = true;
  };
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(run);
})();
