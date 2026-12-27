/* Riva Strategies Shared UI Helper: Mobile Nav, Cookie Settings, Campaign ID */
(function () {
  var usesFlagshipChrome = !!document.querySelector('link[rel="stylesheet"][href*="flagship.css"]');

  if (usesFlagshipChrome) {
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
        } else if (window.RivaConsent && typeof window.RivaConsent.open === 'function') {
          window.RivaConsent.open();
        } else {
          try { localStorage.removeItem('riva_cookie_consent_v1'); } catch (e) {}
          window.location.reload();
        }
      });
    }
  }

  var STORAGE_KEY = 'riva_cid';
  var CAMPAIGN_ID_PATTERN = /^[A-Z0-9]+(?:-[A-Z0-9]+){2,}$/;

  function validateCampaignId(raw) {
    if (raw == null) return '';
    var cid = String(raw).trim().toUpperCase().replace(/[^A-Z0-9-]/g, '');
    if (!cid || cid.length > 64) return '';
    if (!CAMPAIGN_ID_PATTERN.test(cid)) return '';
    return cid;
  }

  function readStoredCampaignId() {
    try {
      return validateCampaignId(sessionStorage.getItem(STORAGE_KEY) || '');
    } catch (e) {
      return '';
    }
  }

  function persistCampaignId(cid) {
    if (!cid) return;
    try { sessionStorage.setItem(STORAGE_KEY, cid); } catch (e) {}
  }

  function captureCampaignId() {
    var params = new URLSearchParams(window.location.search);
    var fromCid = validateCampaignId(params.get('cid'));
    var fromUtm = validateCampaignId(params.get('utm_campaign'));
    var cid = fromCid || fromUtm || readStoredCampaignId();
    if (cid) persistCampaignId(cid);
    return cid;
  }

  function applyCampaignId(cid) {
    var value = cid || '';
    var fields = document.querySelectorAll('input[name="campaign_id"], input[name="cid"], #f-cid');
    for (var i = 0; i < fields.length; i++) {
      fields[i].value = value;
    }
  }

  function syncCampaignId() {
    var cid = captureCampaignId();
    applyCampaignId(cid);
    return cid;
  }

  window.RivaCampaign = {
    validate: validateCampaignId,
    capture: captureCampaignId,
    apply: applyCampaignId,
    sync: syncCampaignId,
    get: function () {
      return captureCampaignId();
    }
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', syncCampaignId);
  } else {
    syncCampaignId();
  }
})();
