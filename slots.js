/* Image slots (SHOTS.md): an <img> that fails to load tries its data-fallback once (an older picture,
   and the caption says so), then leaves a labelled box in its place. Loaded in <head>, before the
   images, so their onerror can call it. */
function shotMiss(img) {
  var fig = img.closest('figure');
  var fb = img.getAttribute('data-fallback');
  if (fb) {
    img.removeAttribute('data-fallback');
    if (fig) fig.classList.add('fallback');
    img.src = fb;
    return;
  }
  if (fig) fig.classList.remove('fallback');
  img.parentNode.classList.add('missing');
  img.parentNode.removeChild(img);
}
