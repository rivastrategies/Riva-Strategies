/* Shared lead-form submitter for rivastrategies.com.
   Set RIVA_LEAD_ENDPOINT after Jordan deploys the Worker. Placeholder until then. */
(function () {
  'use strict';

  var RIVA_LEAD_ENDPOINT = 'https://riva-lead-endpoint.REPLACE_AFTER_DEPLOY.workers.dev';
  var UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  var UTM_STORE = 'riva_utm';

  function endpoint() {
    return window.RIVA_LEAD_ENDPOINT || RIVA_LEAD_ENDPOINT;
  }

  function readUtms() {
    var params = new URLSearchParams(window.location.search);
    var found = {};
    var any = false;
    UTM_KEYS.forEach(function (key) {
      var value = String(params.get(key) || '').trim().slice(0, 160);
      found[key] = value;
      if (value) any = true;
    });
    if (any) {
      try { sessionStorage.setItem(UTM_STORE, JSON.stringify(found)); } catch (e) {}
      return found;
    }
    try {
      var stored = JSON.parse(sessionStorage.getItem(UTM_STORE) || '{}');
      UTM_KEYS.forEach(function (key) {
        found[key] = String(stored[key] || '').trim().slice(0, 160);
      });
    } catch (e) {}
    return found;
  }

  function campaignId(form) {
    if (window.RivaCampaign && typeof window.RivaCampaign.sync === 'function') {
      window.RivaCampaign.sync();
    }
    var field = form.querySelector('input[name="campaign_id"], input[name="cid"], #f-cid');
    return field ? String(field.value || '').trim() : '';
  }

  function fieldsFromForm(form) {
    var data = new FormData(form);
    var fields = {};
    data.forEach(function (value, key) {
      if (key === 'website_hp' || key === 'campaign_id' || key === 'cid') return;
      fields[key] = String(value || '').trim();
    });
    return fields;
  }

  function setBusy(form, busy) {
    var button = form.querySelector('button[type="submit"]');
    if (!button) return;
    if (busy) {
      button.dataset.originalLabel = button.dataset.originalLabel || button.textContent;
      button.disabled = true;
      button.setAttribute('aria-busy', 'true');
      button.textContent = 'Sending';
    } else {
      button.disabled = false;
      button.removeAttribute('aria-busy');
      if (button.dataset.originalLabel) button.textContent = button.dataset.originalLabel;
    }
  }

  function statusBox(form) {
    var id = form.getAttribute('data-status-box');
    return id ? document.getElementById(id) : null;
  }

  function showStatus(form, kind, message, mailtoHref) {
    var box = statusBox(form);
    if (!box) return;
    box.hidden = false;
    box.setAttribute('role', 'status');
    box.setAttribute('aria-live', 'polite');
    var heading = box.querySelector('[data-status-heading]');
    var text = box.querySelector('[data-status-text]');
    var fallback = box.querySelector('[data-mailto-fallback]');
    if (heading) heading.textContent = kind === 'success' ? 'Request Received' : 'Request Not Sent';
    if (text) text.textContent = message;
    if (fallback) {
      if (kind === 'error' && mailtoHref) {
        fallback.hidden = false;
        fallback.style.display = fallback.classList.contains('btn') ? '' : 'inline';
        fallback.setAttribute('href', mailtoHref);
      } else {
        fallback.hidden = true;
        fallback.style.display = 'none';
      }
    }
    box.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function mailtoFallback(form, fields) {
    var subject = 'Riva Strategies Request From ' + (fields.company || fields.name || 'Website Visitor');
    var lines = Object.keys(fields).map(function (key) {
      return key + ': ' + fields[key];
    });
    return 'mailto:growth@rivastrategies.com?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
  }

  function fireSuccessEvent(form, campaign) {
    var eventName = form.getAttribute('data-success-event');
    if (!eventName) return;
    if (window.RivaConsent && typeof window.RivaConsent.event === 'function') {
      window.RivaConsent.event(eventName, {
        form_id: form.getAttribute('data-lead-form') || form.id,
        campaign_id: campaign || 'DIRECT'
      });
    }
  }

  function bind(form) {
    if (form.dataset.leadBound === 'true') return;
    form.dataset.leadBound = 'true';
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (!form.reportValidity()) return;
      var honeypot = form.querySelector('input[name="website_hp"]');
      if (honeypot && String(honeypot.value || '').trim() !== '') return;

      var fields = fieldsFromForm(form);
      var campaign = campaignId(form);
      var utms = readUtms();
      var payload = {
        form_id: form.getAttribute('data-lead-form'),
        page: window.location.pathname,
        campaign_id: campaign,
        plan_interest: fields.plan || '',
        website_hp: honeypot ? String(honeypot.value || '') : '',
        fields: fields,
        utms: utms
      };

      setBusy(form, true);
      fetch(endpoint(), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (response) {
        return response.json().then(function (data) {
          return { response: response, data: data };
        }).catch(function () {
          return { response: response, data: {} };
        });
      }).then(function (result) {
        setBusy(form, false);
        if (result.response.ok && result.data && result.data.ok) {
          showStatus(form, 'success', form.getAttribute('data-success-message') || 'Thank you. Riva Strategies received your request and will follow up.');
          fireSuccessEvent(form, campaign);
          form.reset();
          if (window.RivaCampaign && typeof window.RivaCampaign.sync === 'function') {
            window.RivaCampaign.sync();
          }
          return;
        }
        showStatus(
          form,
          'error',
          'The request could not be sent. Call 832-905-0570, or use the email fallback below.',
          mailtoFallback(form, fields)
        );
      }).catch(function () {
        setBusy(form, false);
        showStatus(
          form,
          'error',
          'The request could not be sent. Call 832-905-0570, or use the email fallback below.',
          mailtoFallback(form, fields)
        );
      });
    });
  }

  function start() {
    readUtms();
    document.querySelectorAll('form[data-lead-form]').forEach(bind);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
