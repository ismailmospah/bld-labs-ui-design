/* ================================================================
   BLD LABS — contact page · EmailJS integration
================================================================ */
(function contactPage() {
  const SERVICE_ID  = 'service_92197rr';
  const TEMPLATE_ID = 'template_0pkbtri';
  const PUBLIC_KEY  = '-vRpD7rblXOjDMu1N';

  // per-page copy overrides (the Arabic contact page sets window.BLD_I18N before this script)
  const T = Object.assign({
    sending: 'SENDING…',
    send: 'SEND BRIEF →',
    error: '▮ Something went wrong — please try again or reach us on WhatsApp.',
    success: '/contact-success',
  }, window.BLD_I18N || {});

  emailjs.init(PUBLIC_KEY);

  const form        = document.getElementById('cform');
  const btn         = document.getElementById('cformBtn');
  const errorBox    = document.getElementById('cformError');
  const cfService   = document.getElementById('cfService');
  const cfOtherSvc  = document.getElementById('cfOtherServiceWrap');
  const cfOtherSvcIn= document.getElementById('cfOtherService');
  const cfCountry   = document.getElementById('cfCountry');
  const cfOtherCtr  = document.getElementById('cfOtherCountryWrap');
  const cfOtherCtrIn= document.getElementById('cfOtherCountry');

  cfService.addEventListener('change', () => {
    const isOther = cfService.value === 'other';
    cfOtherSvc.style.display = isOther ? 'flex' : 'none';
    cfOtherSvcIn.required = isOther;
  });

  cfCountry.addEventListener('change', () => {
    const isOther = cfCountry.value === 'other';
    cfOtherCtr.style.display = isOther ? 'flex' : 'none';
    cfOtherCtrIn.required = isOther;
  });

  // Meta Pixel: fire Lead only after the brief was actually sent, then give the
  // request a moment to leave before we navigate to the success page.
  function trackLead() {
    if (typeof window.fbq !== 'function') return Promise.resolve();
    try {
      window.fbq('track', 'Lead', {
        content_name: 'Contact form',
        content_category: document.documentElement.lang === 'ar' ? 'contact_ar' : 'contact_en',
      }, { eventID: 'lead-' + Date.now() + '-' + Math.random().toString(36).slice(2, 10) });
    } catch (_) { /* never block the redirect on tracking */ }
    return new Promise(r => setTimeout(r, 600));
  }

  form.addEventListener('submit', async e => {
    e.preventDefault();
    errorBox.style.display = 'none';

    if (!form.checkValidity()) { form.reportValidity(); return; }

    const fd = new FormData(form);

    const service = cfService.value === 'other'
      ? `Other: ${fd.get('service_other') || ''}`.trim()
      : cfService.value;

    const country = cfCountry.value === 'other'
      ? fd.get('country_other') || ''
      : cfCountry.value;

    const payload = {
      from_name:       fd.get('from_name'),
      whatsapp_number: fd.get('whatsapp_number'),
      country,
      company_name:    fd.get('company_name'),
      service,
      budget:          fd.get('budget') || 'Not specified',
      industry:        fd.get('industry') || 'Not specified',
      message:         fd.get('message') || 'Not specified',
    };

    btn.textContent = T.sending;
    btn.disabled = true;

    try {
      const res = await emailjs.send(SERVICE_ID, TEMPLATE_ID, payload);
      if (res.status !== 200) throw new Error('send failed');
      await trackLead();
      window.location.href = T.success;
    } catch (err) {
      errorBox.textContent = T.error;
      errorBox.style.display = 'block';
      btn.textContent = T.send;
      btn.disabled = false;
    }
  });
})();
