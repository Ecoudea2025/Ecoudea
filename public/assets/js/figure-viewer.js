/**
 * Ecoudea Figure Viewer — Visor Pro para figuras estáticas (<figure class="eco-figure">).
 * Agrega botón "Ampliar" (modal con zoom y modo alto contraste) y descarga SVG.
 */
(function () {
  'use strict';

  function enhanceFigure(fig) {
    if (fig.dataset.viewerReady) return;
    fig.dataset.viewerReady = '1';

    const bar = document.createElement('div');
    bar.className = 'eco-fig-bar';

    const btnZoom = document.createElement('button');
    btnZoom.type = 'button';
    btnZoom.className = 'ep-btn';
    btnZoom.textContent = '⛶ Ampliar';
    btnZoom.title = 'Abrir figura ampliada con zoom y alto contraste';

    const btnContrast = document.createElement('button');
    btnContrast.type = 'button';
    btnContrast.className = 'ep-btn';
    btnContrast.textContent = '◐ Contraste';
    btnContrast.title = 'Alternar alto contraste';
    btnContrast.onclick = () => {
      const on = fig.classList.toggle('eco-fig-hi-contrast');
      btnContrast.classList.toggle('is-active', on);
    };

    bar.append(btnContrast, btnZoom);
    fig.insertBefore(bar, fig.firstChild);

    btnZoom.onclick = () => openFigureModal(fig);
    fig.querySelectorAll('img').forEach((img) => {
      img.style.cursor = 'zoom-in';
      img.addEventListener('click', () => openFigureModal(fig));
    });
  }

  function activeImgSrc(fig) {
    const imgs = Array.from(fig.querySelectorAll('img'));
    const visible = imgs.find((im) => getComputedStyle(im).display !== 'none');
    return (visible || imgs[0])?.getAttribute('src') || '';
  }

  function openFigureModal(fig) {
    const src = activeImgSrc(fig);
    if (!src) return;
    const caption = fig.querySelector('figcaption')?.textContent || 'Figura';

    const dlg = document.createElement('dialog');
    dlg.className = 'eco-modal';
    const shell = document.createElement('div');
    shell.className = 'eco-modal-shell';

    let zoom = 1;
    let hiContrast = fig.classList.contains('eco-fig-hi-contrast');

    const top = document.createElement('div');
    top.className = 'flex flex-wrap items-center justify-between gap-3 px-5 py-3 border-b border-border-subtle bg-card';
    const title = document.createElement('div');
    title.className = 'text-sm font-semibold text-text truncate max-w-2xl';
    title.textContent = caption;

    const tools = document.createElement('div');
    tools.className = 'flex flex-wrap items-center gap-2';

    const bIn = document.createElement('button');
    bIn.type = 'button'; bIn.className = 'ep-btn'; bIn.textContent = '+ Zoom';
    const bOut = document.createElement('button');
    bOut.type = 'button'; bOut.className = 'ep-btn'; bOut.textContent = '− Zoom';
    const bFit = document.createElement('button');
    bFit.type = 'button'; bFit.className = 'ep-btn'; bFit.textContent = '1:1';
    const bHC = document.createElement('button');
    bHC.type = 'button'; bHC.className = 'ep-btn' + (hiContrast ? ' is-active' : '');
    bHC.textContent = '◐ Alto contraste';
    const bDl = document.createElement('a');
    bDl.className = 'ep-btn no-underline';
    bDl.textContent = '↓ SVG';
    bDl.href = src;
    bDl.download = src.split('/').pop() || 'figura.svg';
    const bClose = document.createElement('button');
    bClose.type = 'button'; bClose.className = 'ep-btn font-bold'; bClose.textContent = '✕ Cerrar';

    tools.append(bOut, bFit, bIn, bHC, bDl, bClose);
    top.append(title, tools);

    const stage = document.createElement('div');
    stage.className = 'flex-1 overflow-auto flex items-center justify-center p-6 bg-surface';
    const img = document.createElement('img');
    img.src = src;
    img.alt = caption;
    img.className = 'max-w-full max-h-full transition-transform duration-150 rounded-xl';

    const apply = () => {
      img.style.transform = `scale(${zoom})`;
      img.style.transformOrigin = 'center center';
      stage.classList.toggle('eco-fig-hi-contrast', hiContrast);
      bHC.classList.toggle('is-active', hiContrast);
    };

    bIn.onclick = () => { zoom = Math.min(3.5, zoom * 1.25); apply(); };
    bOut.onclick = () => { zoom = Math.max(0.6, zoom / 1.25); apply(); };
    bFit.onclick = () => { zoom = 1; apply(); };
    bHC.onclick = () => { hiContrast = !hiContrast; apply(); };
    bClose.onclick = () => dlg.close();
    stage.addEventListener('wheel', (e) => {
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault();
      zoom = e.deltaY < 0 ? Math.min(3.5, zoom * 1.12) : Math.max(0.6, zoom / 1.12);
      apply();
    }, { passive: false });

    stage.appendChild(img);
    shell.append(top, stage);
    dlg.appendChild(shell);
    dlg.addEventListener('close', () => dlg.remove());
    document.body.appendChild(dlg);
    apply();
    dlg.showModal();
  }

  function init() {
    document.querySelectorAll('figure.eco-figure').forEach(enhanceFigure);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
