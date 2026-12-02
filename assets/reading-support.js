(() => {
  'use strict';
  const content = document.getElementById('ptx-content');
  if (!content) return;
  const bar = document.createElement('div');
  bar.className = 'wc-reading-tools';
  bar.setAttribute('role', 'group');
  bar.setAttribute('aria-label', 'Reading options');
  let large = false, spaced = false;
  try { large = localStorage.getItem('wc-am-large') === 'true'; spaced = localStorage.getItem('wc-am-space') === 'true'; } catch (_) {}
  const apply = () => { content.classList.toggle('wc-large-text', large); content.classList.toggle('wc-spaced-text', spaced); };
  const button = (label, action) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = label; b.addEventListener('click', action); bar.append(b); return b; };
  const largeButton = button('Larger text', () => { large = !large; largeButton.setAttribute('aria-pressed', String(large)); try { localStorage.setItem('wc-am-large', String(large)); } catch (_) {} apply(); });
  const spaceButton = button('More spacing', () => { spaced = !spaced; spaceButton.setAttribute('aria-pressed', String(spaced)); try { localStorage.setItem('wc-am-space', String(spaced)); } catch (_) {} apply(); });
  largeButton.setAttribute('aria-pressed', String(large)); spaceButton.setAttribute('aria-pressed', String(spaced));
  const glossary = document.createElement('a'); glossary.href = 'glossary.html'; glossary.textContent = 'Glossary'; bar.append(glossary);
  content.before(bar); apply();
})();
