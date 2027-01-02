(() => {
  const figure = document.getElementById('field-notes');
  const en = document.documentElement.lang.startsWith('en');
  const picture = figure.querySelector('picture');
  const caption = figure.querySelector('figcaption');
  const buttons = figure.querySelectorAll('button');
  const photos = [
    [picture, caption],
    [1928, en ? 'Yu-Ting Shih at ICEET 2026' : '施育廷於ICEET 2026研討會現場', '2026.05.20'],
    [480, en ? 'Yu-Ting Shih (Andrew Shih)' : '施育廷（Yu-Ting Shih）', 'NTCU']
  ];
  caption.setAttribute('aria-live','polite');
  const original = caption.innerHTML;
  buttons.forEach((button, i) => button.addEventListener('click', () => {
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    if (!i) {
      figure.firstElementChild.replaceWith(picture);
      caption.innerHTML = original;
      return;
    }
    const [width, title, note] = photos[i];
    const img = new Image();
    img.alt = title;
    img.src = 'assets/field-' + width + '.jpg';
    img.className = 'field-photo';
    figure.firstElementChild.replaceWith(img);
    const label = document.createElement('strong');
    label.textContent = title;
    caption.replaceChildren(label, note);
  }));
})();
