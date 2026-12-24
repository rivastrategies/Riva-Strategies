/* Riva Strategies Shared UI Helper — Mobile Nav, Cookie Settings, Campaign ID */
(function () {
  var menuBtn = document.getElementById('mobile-menu-btn');
  var drawer = document.getElementById('mobile-drawer');
  if (menuBtn && drawer) {
    menuBtn.addEventListener('click', function () {
      var expanded = menuBtn.getAttribute('aria-expanded') === 'true';
      menuBtn.setAttribute('aria-expanded', String(!expanded));
      drawer.classList.toggle('is-open', !expanded);
    });
  }

  var cookieBtn = document.getElementById('open-cookie-settings');
  if (cookieBtn) {
    cookieBtn.addEventListener('click', function () {
      if (window.RivaConsent && typeof window.RivaConsent.openSettings === 'function') {
        window.RivaConsent.openSettings();
      } else {
        try { localStorage.removeItem('riva_cookie_consent_v1'); } catch (e) {}
        window.location.reload();
      }
    });
  }

  /* Uppercase Campaign ID (?cid=<CLIENT>-<INITIATIVE>-<NN>) capture */
  try {
    var params = new URLSearchParams(window.location.search);
    var rawCid = params.get('cid');
    if (rawCid) {
      var cid = rawCid.trim().toUpperCase().replace(/[^A-Z0-9_-]/g, '');
      if (cid) {
        sessionStorage.setItem('riva_cid', cid);
        var cidFields = document.querySelectorAll('input[name="campaign_id"]');
        cidFields.forEach(function (el) { el.value = cid; });
      }
    } else {
      var saved = sessionStorage.getItem('riva_cid');
      if (saved) {
        var cidFields2 = document.querySelectorAll('input[name="campaign_id"]');
        cidFields2.forEach(function (el) { el.value = saved; });
      }
    }
  } catch (e) {}
})();
