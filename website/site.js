/* Small runtime for the Securicor pages: fills the page template from the component's values and updates it on interaction. */
class DCLogic {
  constructor(props) { this.props = props || {}; }
  setState(patch) { Object.assign(this.state, patch); if (this.update) this.update(); }
}
(function () {
  const get = (scope, path) => path.trim().split('.').reduce((v, k) => (v == null ? v : v[k]), scope);
  const ONE = /^\s*\{\{([^}]+)\}\}\s*$/;
  const fill = (s, scope) => s.replace(/\{\{([^}]+)\}\}/g, (_, p) => { const v = get(scope, p); return v == null ? '' : String(v); });
  function expand(list, scope, out, key) {
    list.forEach((n, i) => {
      if (n.nodeType === 3) { out.appendChild(document.createTextNode(fill(n.data, scope))); return; }
      if (n.nodeType !== 1) return;
      if (n.localName === 'sc-if') {
        if (get(scope, n.getAttribute('value').match(ONE)[1])) expand([...n.childNodes], scope, out, key + '/' + i);
        return;
      }
      if (n.localName === 'sc-for') {
        const as = n.getAttribute('as');
        (get(scope, n.getAttribute('list').match(ONE)[1]) || []).forEach((item) => expand([...n.childNodes], Object.assign({}, scope, { [as]: item }), out, key + '/' + i));
        return;
      }
      const c = n.cloneNode(false); c.__k = key + '/' + i; c.__h = {};
      [...n.attributes].forEach((a) => {
        const m = a.value.match(ONE);
        if (m && a.name.startsWith('on')) { c.removeAttribute(a.name); c.__h[a.name.slice(2)] = get(scope, m[1]); }
        else if (a.value.includes('{{')) c.setAttribute(a.name, fill(a.value, scope));
      });
      expand([...n.childNodes], scope, c, '');
      out.appendChild(c);
    });
  }
  function bind(el, handlers) {
    if (!handlers) return;
    el.__h = handlers; el.__b = el.__b || {};
    Object.keys(handlers).forEach((t) => {
      if (!el.__b[t]) { el.__b[t] = 1; el.addEventListener(t, (e) => el.__h[t] && el.__h[t](e)); }
    });
  }
  function adopt(n) {
    const c = document.importNode(n, false);
    if (n.nodeType === 1) { c.__k = n.__k; bind(c, n.__h); n.childNodes.forEach((k) => c.appendChild(adopt(k))); }
    return c;
  }
  function morph(to, from) {
    const a = [...to.childNodes], b = [...from.childNodes];
    b.forEach((n, i) => {
      const o = a[i];
      if (!o) { to.appendChild(adopt(n)); return; }
      if (o.nodeName !== n.nodeName || (o.__k && o.__k !== n.__k)) { to.replaceChild(adopt(n), o); return; }
      if (n.nodeType === 3) { if (o.data !== n.data) o.data = n.data; return; }
      [...n.attributes].forEach((x) => { if (o.getAttribute(x.name) !== x.value) o.setAttribute(x.name, x.value); });
      [...o.attributes].forEach((x) => { if (!n.hasAttribute(x.name)) o.removeAttribute(x.name); });
      o.__k = n.__k; bind(o, n.__h); morph(o, n);
    });
    a.slice(b.length).forEach((o) => o.remove());
  }
  window.startPage = function (Component) {
    const tpl = document.getElementById('page-template'), root = document.getElementById('page'), app = new Component({});
    app.update = () => { const d = tpl.content.cloneNode(false); expand([...tpl.content.childNodes], app.renderVals(), d, ''); morph(root, d); };
    app.update();
    const reapply = pauseOffscreen(root);
    const render = app.update;
    app.update = () => { render(); reapply(); }; // morph resets class attributes to the template's
  };
  // Endless decorative animations (map routes and pulse, compass ring, logo marquee) keep the
  // browser repainting even when nobody can see them. Pause them while their section is off screen.
  function pauseOffscreen(root) {
    if (!('IntersectionObserver' in window)) return () => {};
    const css = document.createElement('style');
    css.textContent = '.is-off .route,.is-off .ping,.is-off .spin,.is-off .float,.is-off .marquee{animation-play-state:paused}';
    document.head.appendChild(css);
    const off = new Map();
    const apply = (s) => s.classList.toggle('is-off', off.get(s) === true);
    const io = new IntersectionObserver((entries) => entries.forEach((e) => { off.set(e.target, !e.isIntersecting); apply(e.target); }), { rootMargin: '200px 0px' });
    root.querySelectorAll('section, footer').forEach((s) => { if (s.querySelector('.route,.ping,.spin,.float,.marquee')) io.observe(s); });
    return () => off.forEach((_, s) => apply(s));
  }
})();
