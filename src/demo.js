{ // Kleine Demos in den App-Bildern
  const raw = 'hast du morgen zeit fürs kino? ich hab karten für den neun film';
  const de = 'Hast du morgen Zeit fürs Kino? Ich habe Karten für den neuen Film.';
  const en = 'Do you have time for the cinema tomorrow? I have tickets for the new film.';
  for (const s of document.querySelectorAll('[data-nib]')) {
    const f = s.querySelector('.field'), fix = s.querySelector('[data-fix]'), tr = s.querySelector('[data-tr]');
    const set = (t, b) => { f.textContent = t; fix.textContent = b === fix ? 'Rückgängig' : 'Korrigieren'; tr.textContent = b === tr ? 'Rückgängig' : 'Übersetzen'; };
    fix.onclick = () => f.textContent === de ? set(raw) : set(de, fix);
    tr.onclick = () => f.textContent === en ? set(raw) : set(en, tr);
  }
  for (const r of document.querySelectorAll('[data-ask]')) {
    const say = t => { r.innerHTML = '<b style="min-height:44px;display:flex;align-items:center"></b>'; r.firstChild.textContent = t; };
    r.querySelector('[data-yes]').onclick = () => say('Das steht fest. Guten Appetit!');
    r.querySelector('[data-alt]').onclick = () => say('Dann such ein anderes Gericht aus.');
  }
}
