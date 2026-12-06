(function(){
  'use strict';

  /* ============================================================
     FORM ENDPOINT. TODO(dev): set this before launch.
     Any service that accepts a POST of form data works, e.g.
       'https://formspree.io/f/XXXXXXX'  or a CRM / Zapier webhook URL.
     While it is empty the site runs in DEMO mode: forms validate and
     show the thank-you state, but NOTHING IS SENT (a console warning says so).
     ============================================================ */
  var FORM_ENDPOINT = '';

  var $ = function(s,c){return (c||document).querySelector(s)};
  var $$ = function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};

  /* ---------- Mobile menu ---------- */
  var toggle = $('.menu-toggle'), mnav = $('#mobile-nav');
  if (toggle) toggle.addEventListener('click', function(){
    var open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', String(!open));
    toggle.setAttribute('aria-label', open ? 'Open menu' : 'Close menu');
    toggle.querySelector('use').setAttribute('href', open ? '#i-menu' : '#i-close');
    mnav.classList.toggle('open', !open);
  });
  $$('#mobile-nav a').forEach(function(a){a.addEventListener('click',function(){ if(toggle.getAttribute('aria-expanded')==='true') toggle.click(); })});

  /* ---------- FAQ accordion ---------- */
  $$('.faq-q').forEach(function(btn){
    btn.addEventListener('click', function(){
      var panel = document.getElementById(btn.getAttribute('aria-controls'));
      var open = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!open));
      panel.hidden = open;
    });
  });

  /* ---------- Portfolio filter ---------- */
  $$('.filter-btn').forEach(function(btn){
    btn.addEventListener('click', function(){
      var f = btn.getAttribute('data-filter');
      $$('.filter-btn').forEach(function(b){ b.setAttribute('aria-pressed', String(b === btn)); });
      $$('.pf-item').forEach(function(it){ it.hidden = !(f === 'all' || it.getAttribute('data-cat') === f); });
    });
  });

  /* ---------- Validation helpers ---------- */
  function validateField(input){
    var wrap = input.closest('.field');
    var ok = input.checkValidity();
    if (input.type === 'tel' && input.value) ok = ok && input.value.replace(/\D/g,'').length >= 10;
    if (wrap) wrap.classList.toggle('invalid', !ok);
    input.setAttribute('aria-invalid', String(!ok));
    return ok;
  }
  function validateGroup(group){
    var name = group.getAttribute('data-required-group');
    var ok = !!group.querySelector('input[name="'+name+'"]:checked');
    var holder = group.classList.contains('choice-grid') ? group.parentNode : group;
    holder.classList.toggle('group-invalid', !ok);
    return ok;
  }
  function validateScope(scope){
    var first = null, allOk = true;
    $$('input[required]:not([type=radio]), select[required], textarea[required]', scope).forEach(function(i){
      if (!validateField(i)) { allOk = false; first = first || i; }
    });
    $$('[data-required-group]', scope).forEach(function(g){
      if (!validateGroup(g)) { allOk = false; first = first || g.querySelector('input'); }
    });
    if (first) first.focus();
    return allOk;
  }
  $$('.js-lead-form input, .js-lead-form select, .js-lead-form textarea').forEach(function(el){
    el.addEventListener('blur', function(){ if (el.required && el.type !== 'radio' && el.value) validateField(el); });
    el.addEventListener('input', function(){ var w = el.closest('.field'); if (w && w.classList.contains('invalid')) validateField(el); });
    el.addEventListener('change', function(){ if (el.type === 'radio') { var g = el.closest('[data-required-group]'); if (g) validateGroup(g); } });
  });

  /* ---------- Submit (all lead forms) ---------- */
  function submitLead(form){
    var hp = form.querySelector('input[name="website"]');
    if (hp && hp.value) { showThanks(form); return; } // bot: pretend success, send nothing
    var data = new FormData(form);
    data.append('form_name', form.getAttribute('data-form-name') || 'lead');
    data.append('page', location.href);
    var btn = form.querySelector('[type="submit"]:not([hidden])');
    clearError(form);
    if (!FORM_ENDPOINT) {
      console.warn('[SWR] FORM_ENDPOINT is not set: demo mode, submission NOT sent.', Object.fromEntries(data));
      return done(form);
    }
    if (btn) { btn.disabled = true; btn.setAttribute('aria-busy','true'); }
    fetch(FORM_ENDPOINT, { method:'POST', body:data, headers:{'Accept':'application/json'} })
      .then(function(r){ if (!r.ok) throw new Error(r.status); done(form); })
      .catch(function(){ showError(form); })
      .then(function(){ if (btn) { btn.disabled = false; btn.removeAttribute('aria-busy'); } });
  }
  function done(form){
    if (window.dataLayer) window.dataLayer.push({event:'generate_lead', form_name: form.getAttribute('data-form-name')});
    showThanks(form);
  }
  function showThanks(form){
    form.classList.add('is-sent');
    var s = form.querySelector('.form-success'); if (s) s.focus();
  }
  function clearError(form){ var e = form.querySelector('.form-send-error'); if (e) e.remove(); }
  function showError(form){
    var e = document.createElement('p');
    e.className = 'form-send-error'; e.setAttribute('role','alert');
    e.innerHTML = 'Sorry, your request could not be sent. Please call us at <a href="tel:+16082717171">(608)&nbsp;271-7171</a> or try again.';
    var body = form.querySelector('.form-body') || form;
    body.appendChild(e);
  }

  $$('.js-lead-form').forEach(function(f){
    if (f.id === 'quote-form') return; // multi-step form handled below
    f.addEventListener('submit', function(e){ e.preventDefault(); if (validateScope(f)) submitLead(f); });
  });

  /* ---------- Multi-step quote ---------- */
  var qf = $('#quote-form');
  if (qf) {
    var steps = $$('.q-step', qf), bar = $('#q-bar'), labels = $$('.progress-labels li', qf), status = $('#q-status');
    var names = ['Property type','Project details','Contact details'];
    var cur = 0;
    function go(n){
      steps[cur].hidden = true; cur = n; steps[cur].hidden = false;
      bar.style.width = ((cur+1)/steps.length*100) + '%';
      labels.forEach(function(l,i){ l.className = i < cur ? 'done' : (i === cur ? 'active' : ''); });
      status.textContent = 'Step ' + (cur+1) + ' of ' + steps.length + ': ' + names[cur];
      var legend = steps[cur].querySelector('legend'); legend.setAttribute('tabindex','-1'); legend.focus({preventScroll:true});
      var top = qf.getBoundingClientRect().top + window.pageYOffset - 100;
      if (qf.getBoundingClientRect().top < 80) window.scrollTo({top:top, behavior:'smooth'});
    }
    $$('.js-next', qf).forEach(function(b){ b.addEventListener('click', function(){ if (validateScope(steps[cur])) go(cur+1); }); });
    $$('.js-prev', qf).forEach(function(b){ b.addEventListener('click', function(){ go(cur-1); }); });
    qf.addEventListener('submit', function(e){
      e.preventDefault();
      if (cur < steps.length - 1) { if (validateScope(steps[cur])) go(cur+1); return; }
      if (validateScope(steps[cur])) submitLead(qf);
    });

    /* Prefill from CTAs (e.g. "Get a Commercial Quote", "Schedule a Roof Inspection") */
    $$('[data-prefill]').forEach(function(a){
      a.addEventListener('click', function(){
        if (qf.classList.contains('is-sent')) return;
        var r = document.getElementById('pt-' + a.getAttribute('data-prefill'));
        if (r) r.checked = true;
        var svc = a.getAttribute('data-service');
        if (svc) $('#qf-service').value = svc;
        if (cur === 0 && r) go(1);
      });
    });
  }

  /* ---------- Careers: preselect position from job card ---------- */
  $$('[data-position]').forEach(function(b){
    b.addEventListener('click', function(){
      var sel = $('#ap-position'); if (!sel) return;
      $$('option', sel).forEach(function(o){ if (o.textContent === b.getAttribute('data-position')) sel.value = o.value || o.textContent; });
    });
  });

  /* ---------- Footer year ---------- */
  var y = $('#yr'); if (y) y.textContent = new Date().getFullYear();
})();
