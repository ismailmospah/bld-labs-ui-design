/* ================================================================
   BLD LABS — Meta Pixel intent events (loaded after the base pixel)
   ViewContent      → someone opened the contact page
   StartProjectClick→ someone clicked a button/link that goes to the contact page
   Contact          → someone clicked WhatsApp / email / phone
   Lead             → the contact form was sent (fired on /contact-success,
                      only when the form itself sent them there)
================================================================ */
(function bldTrack() {
  if (typeof window.fbq !== 'function') return;
  const path = location.pathname.replace(/\.html$/, '').replace(/\/+$/, '') || '/';
  const lang = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  const isContact = path === '/contact' || path === '/ar/contact';
  const isSuccess = path === '/contact-success' || path === '/ar/contact-success';

  function track(name, params, custom) {
    try { window.fbq(custom ? 'trackCustom' : 'track', name, Object.assign({ lang, page: path }, params)); } catch (_) {}
  }

  if (isContact) track('ViewContent', { content_name: 'Contact page' });

  if (isSuccess) {
    let id = null;
    try { id = sessionStorage.getItem('bld_lead_id'); sessionStorage.removeItem('bld_lead_id'); } catch (_) {}
    if (id) {
      try {
        window.fbq('track', 'Lead', { content_name: 'Contact form', lang }, { eventID: id });
      } catch (_) {}
    }
  }

  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    const href = a.getAttribute('href') || '';
    const label = (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 60);
    if (/wa\.me|whatsapp\.com/i.test(href)) return track('Contact', { method: 'whatsapp', label });
    if (/^mailto:/i.test(href)) return track('Contact', { method: 'email', label });
    if (/^tel:/i.test(href)) return track('Contact', { method: 'phone', label });
    let url;
    try { url = new URL(href, location.href); } catch (_) { return; }
    const target = url.pathname.replace(/\.html$/, '').replace(/\/+$/, '');
    if (url.hostname.replace(/^www\./, '') !== location.hostname.replace(/^www\./, '')) return;
    if (target !== '/contact' && target !== '/ar/contact') return;
    if (isContact) return; // language switch on the contact page itself
    track('StartProjectClick', { label }, true);
  }, true);
})();
