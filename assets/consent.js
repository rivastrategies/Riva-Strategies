/* Consent gate for rivastrategies.com.
   Non-essential tags stay unloaded until the visitor clicks Accept.
   Decline, withdrawal, and Global Privacy Control load nothing. */
(function () {
  'use strict';

  var GTM_ID = 'GTM-N6K5CFV7';
  var GA4_ID = 'G-X7VPW9LP87';
  var METRICOOL_CORP = 'c264559c75063c826db960f70f3fd547';
  var METRICOOL_RSP = '2f9b4961364d44c21b9d74e5bc055cc8';
  var STORAGE_KEY = 'riva-consent';
  var MAX_AGE_MS = 180 * 24 * 60 * 60 * 1000;

  var current = document.currentScript;
  var explicitHash = current && current.getAttribute('data-metricool');
  var metricoolHash = explicitHash;
  if (!metricoolHash) {
    metricoolHash = location.pathname.indexOf('/riva-service-partners/') === 0 ? METRICOOL_RSP : METRICOOL_CORP;
  }
  if (metricoolHash === 'off') metricoolHash = '';

  var banner = null;
  var lastTrigger = null;
  var modal = false;

  function gpcEnabled() {
    return navigator.globalPrivacyControl === true;
  }

  function readChoice() {
    try {
      var raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return null;
      var data = JSON.parse(raw);
      if (!data || (data.choice !== 'accept' && data.choice !== 'decline') || typeof data.expires !== 'number') {
        localStorage.removeItem(STORAGE_KEY);
        return null;
      }
      if (Date.now() > data.expires) {
        localStorage.removeItem(STORAGE_KEY);
        return null;
      }
      return data.choice;
    } catch (error) {
      return null;
    }
  }

  function writeChoice(choice) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        choice: choice,
        expires: Date.now() + MAX_AGE_MS
      }));
    } catch (error) {
      /* Storage can be blocked. The choice still applies for this page view. */
    }
  }

  function allowed() {
    return readChoice() === 'accept' && !gpcEnabled();
  }

  function expireCookie(name) {
    var host = location.hostname;
    var domains = ['', host, '.' + host];
    var parts = host.split('.');
    if (parts.length > 2) domains.push('.' + parts.slice(-2).join('.'));
    var expires = 'Thu, 01 Jan 1970 00:00:00 GMT';
    domains.forEach(function (domain) {
      var suffix = domain ? '; domain=' + domain : '';
      document.cookie = name + '=; expires=' + expires + '; path=/' + suffix;
      document.cookie = name + '=; expires=' + expires + '; path=/' + suffix + '; Secure';
    });
  }

  function clearNonEssentialCookies() {
    var names = document.cookie ? document.cookie.split(';') : [];
    names.forEach(function (part) {
      var name = part.split('=')[0].replace(/^\s+/, '');
      if (!name) return;
      if (/^(_ga|_gid|_gat|_gcl|_gac_|_fbp|_fbc|mtc_|_dc_gtm_|AMP_TOKEN|__utm|_metricool|be_)/i.test(name)) {
        expireCookie(name);
      }
    });
    ['_ga', '_gid', '_gat', '_gcl_au', '_gcl_aw', '_gcl_dc', '_fbp', '_fbc', 'mtc_id', 'mtc_sid'].forEach(expireCookie);
  }

  function loadGtm() {
    if (document.querySelector('script[data-riva-gtm]')) return;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID;
    script.setAttribute('data-riva-gtm', GTM_ID);
    document.head.appendChild(script);
  }

  function loadMetricool() {
    if (!metricoolHash || document.querySelector('script[data-riva-metricool]')) return;
    var script = document.createElement('script');
    script.async = true;
    script.src = 'https://tracker.metricool.com/resources/be.js';
    script.setAttribute('data-riva-metricool', metricoolHash);
    script.onload = function () {
      if (window.beTracker && allowed()) window.beTracker.t({ hash: metricoolHash });
    };
    document.head.appendChild(script);
  }

  function loadTrackers() {
    if (!allowed()) return;
    loadGtm();
    loadMetricool();
  }

  function trackEvent(name, params) {
    if (!allowed()) return;
    window.dataLayer = window.dataLayer || [];
    var payload = { send_to: GA4_ID };
    if (params) {
      Object.keys(params).forEach(function (key) { payload[key] = params[key]; });
    }
    function gtag() { window.dataLayer.push(arguments); }
    gtag('event', name, payload);
  }

  function ensureStyles() {
    if (document.getElementById('riva-consent-styles')) return;
    var style = document.createElement('style');
    style.id = 'riva-consent-styles';
    style.textContent = [
      '.riva-consent{position:fixed;left:0;right:0;bottom:0;z-index:10000;padding:1rem;background:rgba(8,27,69,.28)}',
      '.riva-consent__panel{max-width:42rem;margin:0 auto;background:#fff;color:#12181f;border:2px solid #0a2f73;padding:1.25rem 1.25rem 1rem;box-shadow:0 16px 40px rgba(8,27,69,.25)}',
      '.riva-consent__title{margin:0 0 .4rem;font-size:1.15rem;font-weight:800;line-height:1.3;color:#0a2f73}',
      '.riva-consent p{margin:0 0 .75rem;font-size:1rem;line-height:1.5}',
      '.riva-consent a{color:#0a2f73}',
      '.riva-consent__actions{display:flex;gap:.75rem;margin-top:.25rem}',
      '.riva-consent__actions button{flex:1 1 0;min-height:48px;min-width:8rem;padding:.75rem 1rem;font:inherit;font-weight:800;cursor:pointer;background:#0a2f73;color:#fff;border:2px solid #0a2f73}',
      '.riva-consent__actions button:focus-visible,.riva-consent a:focus-visible{outline:3px solid #c9a24d;outline-offset:3px}',
      'footer button[data-cookie-settings],.riva-legal button{background:transparent;border:0;padding:0;margin:0;color:inherit;font:inherit;letter-spacing:inherit;text-transform:inherit;cursor:pointer;text-decoration:underline;text-underline-offset:.15em}',
      '.riva-legal{display:flex;flex-wrap:wrap;gap:.75rem 1.25rem;align-items:center;justify-content:center;margin-top:1rem}',
      '@media (max-width:480px){.riva-consent__actions{flex-direction:column}.riva-consent__actions button{width:100%}}',
      '@media (prefers-reduced-motion: reduce){.riva-consent,.riva-consent__panel{transition:none;animation:none}}'
    ].join('');
    document.head.appendChild(style);
  }

  function buildBanner() {
    ensureStyles();
    banner = document.createElement('div');
    banner.id = 'riva-consent-banner';
    banner.className = 'riva-consent';
    banner.setAttribute('role', 'region');
    banner.setAttribute('aria-labelledby', 'riva-consent-title');
    banner.innerHTML = [
      '<div class="riva-consent__panel" role="dialog" aria-modal="false" aria-labelledby="riva-consent-title">',
      '<p id="riva-consent-title" class="riva-consent__title">Cookie Choices</p>',
      '<p>Optional analytics stay off unless you choose Accept. Accept loads Google Tag Manager, Google Analytics 4, and Metricool. Decline keeps them off. Read the <a href="/privacy-policy/">Privacy Policy</a>.</p>',
      '<p id="riva-consent-gpc" hidden>Your browser sent Global Privacy Control, so non-essential tracking stays off.</p>',
      '<div class="riva-consent__actions">',
      '<button type="button" id="riva-consent-decline">Decline</button>',
      '<button type="button" id="riva-consent-accept">Accept</button>',
      '</div></div>'
    ].join('');
    var skip = document.querySelector('a.skip, a.skip-link');
    if (skip && skip.parentNode) skip.insertAdjacentElement('afterend', banner);
    else document.body.insertBefore(banner, document.body.firstChild);
    banner.querySelector('#riva-consent-accept').addEventListener('click', function () { choose('accept'); });
    banner.querySelector('#riva-consent-decline').addEventListener('click', function () { choose('decline'); });
    banner.addEventListener('keydown', onKeydown);
    banner.hidden = true;
  }

  function focusable() {
    return Array.prototype.slice.call(banner.querySelectorAll('a[href], button:not([disabled])'));
  }

  function onKeydown(event) {
    if (event.key === 'Escape' && modal) {
      event.preventDefault();
      closeSettings();
      return;
    }
    if (!modal || event.key !== 'Tab') return;
    var items = focusable();
    if (!items.length) return;
    var first = items[0];
    var last = items[items.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  }

  function setInert(on) {
    Array.prototype.forEach.call(document.querySelectorAll('header, main, footer, a.skip, a.skip-link'), function (el) {
      if (on) el.setAttribute('inert', '');
      else el.removeAttribute('inert');
    });
  }

  function showBanner(asModal) {
    if (!banner) buildBanner();
    modal = !!asModal;
    var panel = banner.querySelector('.riva-consent__panel');
    panel.setAttribute('aria-modal', modal ? 'true' : 'false');
    var note = banner.querySelector('#riva-consent-gpc');
    note.hidden = !gpcEnabled();
    banner.hidden = false;
    if (modal) {
      setInert(true);
      var decline = banner.querySelector('#riva-consent-decline');
      decline.focus();
    }
  }

  function hideBanner() {
    if (!banner) return;
    banner.hidden = true;
    if (modal) setInert(false);
    modal = false;
  }

  function closeSettings() {
    hideBanner();
    if (lastTrigger && typeof lastTrigger.focus === 'function') lastTrigger.focus();
    lastTrigger = null;
  }

  function choose(choice) {
    if (choice === 'accept' && gpcEnabled()) {
      var note = banner.querySelector('#riva-consent-gpc');
      note.hidden = false;
      note.textContent = 'Global Privacy Control is on, so Accept cannot turn on non-essential tracking.';
      writeChoice('decline');
      clearNonEssentialCookies();
      return;
    }
    var hadTrackers = !!(document.querySelector('script[data-riva-gtm]') || document.querySelector('script[data-riva-metricool]'));
    writeChoice(choice);
    if (choice === 'decline') clearNonEssentialCookies();
    if (choice === 'accept') loadTrackers();
    if (modal) closeSettings();
    else hideBanner();
    if (choice === 'decline' && hadTrackers) location.reload();
  }

  function openSettings(trigger) {
    lastTrigger = trigger || document.activeElement;
    showBanner(true);
  }

  document.addEventListener('click', function (event) {
    var target = event.target;
    if (!target || typeof target.closest !== 'function') return;
    var trigger = target.closest('[data-cookie-settings]');
    if (!trigger) return;
    event.preventDefault();
    openSettings(trigger);
  });

  window.RivaConsent = {
    allowed: allowed,
    open: openSettings,
    event: trackEvent
  };

  function onReady(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn);
    else fn();
  }

  if (!allowed()) clearNonEssentialCookies();
  if (gpcEnabled()) {
    writeChoice('decline');
  } else if (readChoice() === 'accept') {
    loadTrackers();
  } else if (readChoice() !== 'decline') {
    onReady(function () { showBanner(false); });
  }
})();
