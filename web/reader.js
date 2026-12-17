// A page-local preference. No network, cookies or storage required.
for (const el of document.querySelectorAll('select[data-setting]')) {
  const update=()=> {
    const k=el.dataset.setting;
    (k==='mode'?document.documentElement:document.body).dataset[k]=el.value;
  };
  el.addEventListener('change',update);
  update();
}

// Keep ordinary inline math on the text baseline. Give only expressions
// wider than their own line a focusable horizontal scrolling area.
if ('ResizeObserver' in window) {
  const spans = [];
  const displays = [...document.querySelectorAll('.patina main .display')];
  // Keep a position cue visible even when the system hides scrollbars.
  function position(el) {
    const {clientWidth:w, scrollWidth:n, scrollLeft:x} = el;
    if (n <= w + 1) {
      el.style.removeProperty('--math-track');
      return;
    }
    const left = 100 * Math.max(0, Math.min(n - w, Math.abs(x))) / n;
    const right = left + 100 * w / n;
    el.style.setProperty('--math-track', 'linear-gradient(to right,transparent ' +
      left + '%,currentColor ' + left + '% ' + right + '%,transparent ' + right + '%)');
  }
  function measure() {
    const wide = spans.map(({math, box, span}) => {
      const css = getComputedStyle(box);
      // Include trailing punctuation in a constrained inline wrapper.
      return span.scrollWidth > span.clientWidth + 1 ||
        math.getBoundingClientRect().width > box.clientWidth -
        parseFloat(css.paddingInlineStart) - parseFloat(css.paddingInlineEnd) + .5;
    });
    spans.forEach(({span}, i) => {
      if (wide[i] === span.classList.contains('math-scroll')) return;
      span.classList.toggle('math-scroll', wide[i]);
      if (wide[i]) span.tabIndex = 0;
      else span.removeAttribute('tabindex');
    });
    for (const {span} of spans) if (span.classList.contains('math-scroll')) position(span);
    displays.forEach(position);
  }
  let frame = 0;
  const observer = new ResizeObserver(() => {
    if (!frame) frame = requestAnimationFrame(() => {frame = 0; measure()});
  });
  for (const display of displays) {
    observer.observe(display);
    for (const math of display.querySelectorAll('math')) observer.observe(math);
    display.addEventListener('scroll', () => position(display), {passive:true});
  }
  for (const math of document.querySelectorAll('.patina main math:not([display="block"])')) {
    if (math.closest('.display, .katex, mjx-container')) continue;
    const box = math.closest('p, li, aside, figcaption, h1, h2, section, article, main');
    const span = document.createElement('span');
    math.replaceWith(span);
    span.append(math);
    // Keep closing punctuation with a long expression on its own line.
    const next = span.nextSibling;
    if (next && next.nodeType === Node.TEXT_NODE) {
      const tail = next.data.match(/^[.,!?:。，、；：！？）】」』]+/u);
      if (tail) {
        next.splitText(tail[0].length);
        span.append(next);
      }
    }
    span.addEventListener('scroll', () => position(span), {passive:true});
    spans.push({span, math, box});
    observer.observe(box);
    observer.observe(math);
  }
  measure();
}
