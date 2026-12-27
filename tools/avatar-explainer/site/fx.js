/* helpers shared by scenes and engine */
(function () {
  var D = window.DATA;
  var clamp = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
  var ease = function (x) { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
  var back = function (x) { x = clamp(x); var c = 1.70158; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  window.FX = {
    clamp: clamp, ease: ease,
    el: function (parent, css, html, cls) { var e = document.createElement('div'); e.className = 'a ' + (cls || ''); e.style.cssText = css; e.innerHTML = html || ''; parent.appendChild(e); return e; },
    pop: function (e, t, at, dur) { var u = (t - at) / (dur || .28); e.style.opacity = clamp(u * 2); e.style.transform = 'scale(' + (u <= 0 ? .7 : .7 + .3 * back(u)) + ')'; },
    rise: function (e, t, at, dur) { var u = ease((t - at) / (dur || .3)); e.style.opacity = u; e.style.transform = 'translateY(' + (1 - u) * 46 + 'px)'; },
    type: function (s, t, at, cps) { return s.slice(0, Math.max(0, Math.floor((t - at) * (cps || 24)))); },
    logo: D.logo
  };
})();
