const FORM_IDS = new Set(['growth_review', 'contact_review', 'aio_signup']);
const MAX_BODY_BYTES = 32_000;
const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

function json(data, status, origin) {
  const headers = {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    Vary: 'Origin'
  };
  if (origin) {
    headers['Access-Control-Allow-Origin'] = origin;
    headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS';
    headers['Access-Control-Allow-Headers'] = 'Content-Type';
    headers['Access-Control-Max-Age'] = '86400';
  }
  return new Response(JSON.stringify(data), { status, headers });
}

function allowedOrigins(env) {
  return String(env.ALLOWED_ORIGINS || '')
    .split(',')
    .map((value) => value.trim())
    .filter(Boolean);
}

function corsOrigin(request, env) {
  const origin = request.headers.get('Origin') || '';
  return allowedOrigins(env).includes(origin) ? origin : '';
}

function clip(value, max) {
  return String(value == null ? '' : value).trim().slice(0, max);
}

function isEmail(value) {
  return EMAIL_RE.test(value) && value.length <= 254;
}

async function sha256Hex(value) {
  const bytes = new TextEncoder().encode(value);
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

function clientIp(request) {
  return request.headers.get('CF-Connecting-IP') || request.headers.get('X-Forwarded-For') || 'unknown';
}

function collectUtms(body) {
  const source = body.utms && typeof body.utms === 'object' ? body.utms : body;
  return {
    utm_source: clip(source.utm_source, 160),
    utm_medium: clip(source.utm_medium, 160),
    utm_campaign: clip(source.utm_campaign, 160),
    utm_content: clip(source.utm_content, 160),
    utm_term: clip(source.utm_term, 160)
  };
}

function collectFields(formId, body) {
  const fields = body.fields && typeof body.fields === 'object' ? body.fields : body;
  if (formId === 'aio_signup') {
    return {
      name: clip(fields.name, 100),
      email: clip(fields.email, 254),
      company: clip(fields.company, 160),
      website: clip(fields.website, 300),
      revenue: clip(fields.revenue, 80),
      plan: clip(fields.plan, 120),
      markets: clip(fields.markets, 500),
      notes: clip(fields.notes, 4000)
    };
  }
  if (formId === 'contact_review') {
    return {
      name: clip(fields.name, 120),
      email: clip(fields.email, 254),
      company: clip(fields.company, 160),
      website: clip(fields.website, 300),
      phone: clip(fields.phone, 40),
      constraint: clip(fields.constraint, 160),
      division: clip(fields.division, 160),
      current_systems: clip(fields.current_systems, 300),
      situation: clip(fields.situation, 4000),
      outcome: clip(fields.outcome, 4000),
      timing: clip(fields.timing, 80),
      preferred_contact: clip(fields.preferred_contact, 40)
    };
  }
  return {
    name: clip(fields.name, 120),
    email: clip(fields.email, 254),
    company: clip(fields.company, 160),
    website: clip(fields.website, 300),
    constraint: clip(fields.constraint, 160),
    notes: clip(fields.notes, 4000)
  };
}

function validate(formId, fields) {
  const errors = [];
  if (!fields.name) errors.push('name');
  if (!isEmail(fields.email)) errors.push('email');
  if (!fields.company) errors.push('company');
  if (formId === 'aio_signup') {
    if (!fields.website) errors.push('website');
    if (!fields.revenue) errors.push('revenue');
    if (!fields.plan) errors.push('plan');
    if (!fields.markets) errors.push('markets');
  }
  if (formId === 'growth_review' && !fields.constraint) errors.push('constraint');
  if (formId === 'contact_review' && !fields.constraint) errors.push('constraint');
  return errors;
}

function formatLeadText(record) {
  const lines = [
    'New Riva Strategies Lead',
    'Lead ID: ' + record.id,
    'Submitted At: ' + record.created_at,
    'Form ID: ' + record.form_id,
    'Page: ' + (record.page || ''),
    'Plan Interest: ' + (record.plan_interest || ''),
    'Campaign ID: ' + (record.campaign_id || ''),
    'UTM Source: ' + (record.utm_source || ''),
    'UTM Medium: ' + (record.utm_medium || ''),
    'UTM Campaign: ' + (record.utm_campaign || ''),
    'UTM Content: ' + (record.utm_content || ''),
    'UTM Term: ' + (record.utm_term || ''),
    ''
  ];
  const fields = JSON.parse(record.fields_json);
  Object.keys(fields).forEach((key) => {
    lines.push(key + ': ' + (fields[key] || ''));
  });
  return lines.join('\n');
}

async function enforceRateLimit(env, ipHash) {
  const windowSec = Number(env.RATE_LIMIT_WINDOW_SEC || 600);
  const max = Number(env.RATE_LIMIT_MAX || 8);
  const now = Math.floor(Date.now() / 1000);
  const row = await env.DB.prepare('SELECT window_start, count FROM rate_limits WHERE ip_hash = ?')
    .bind(ipHash)
    .first();
  if (!row || now - Number(row.window_start) >= windowSec) {
    await env.DB.prepare(
      'INSERT INTO rate_limits (ip_hash, window_start, count) VALUES (?, ?, 1) ON CONFLICT(ip_hash) DO UPDATE SET window_start = excluded.window_start, count = 1'
    )
      .bind(ipHash, now)
      .run();
    return true;
  }
  if (Number(row.count) >= max) return false;
  await env.DB.prepare('UPDATE rate_limits SET count = count + 1 WHERE ip_hash = ?').bind(ipHash).run();
  return true;
}

async function sendLeadEmail(env, record) {
  const to = env.LEAD_TO || 'jordan@rivastrategies.com';
  const from = env.LEAD_FROM || 'leads@rivastrategies.com';
  if (to !== 'jordan@rivastrategies.com') {
    throw new Error('Lead destination is locked to jordan@rivastrategies.com');
  }
  const fields = JSON.parse(record.fields_json);
  const subject = 'Riva Lead: ' + record.form_id + (fields.company ? ' / ' + fields.company : '');
  await env.LEAD_MAILER.send({
    to,
    from: { email: from, name: 'Riva Strategies Leads' },
    replyTo: fields.email,
    subject,
    text: formatLeadText(record)
  });
}

export default {
  async fetch(request, env) {
    const origin = corsOrigin(request, env);

    if (request.method === 'OPTIONS') {
      if (!origin) return json({ ok: false, error: 'Origin not allowed' }, 403, '');
      return new Response(null, {
        status: 204,
        headers: {
          'Access-Control-Allow-Origin': origin,
          'Access-Control-Allow-Methods': 'POST, OPTIONS',
          'Access-Control-Allow-Headers': 'Content-Type',
          'Access-Control-Max-Age': '86400',
          Vary: 'Origin'
        }
      });
    }

    if (request.method !== 'POST') {
      return json({ ok: false, error: 'Method not allowed' }, 405, origin);
    }

    if (!origin) {
      return json({ ok: false, error: 'Origin not allowed' }, 403, '');
    }

    const length = Number(request.headers.get('Content-Length') || 0);
    if (length > MAX_BODY_BYTES) {
      return json({ ok: false, error: 'Payload too large' }, 413, origin);
    }

    let body;
    try {
      body = await request.json();
    } catch (error) {
      return json({ ok: false, error: 'Invalid JSON' }, 400, origin);
    }

    const honeypot = clip(body.website_hp || body.company_website_hp || '', 200);
    if (honeypot) {
      return json({ ok: true, ignored: true }, 200, origin);
    }

    const formId = clip(body.form_id, 40);
    if (!FORM_IDS.has(formId)) {
      return json({ ok: false, error: 'Unknown form' }, 400, origin);
    }

    const fields = collectFields(formId, body);
    const missing = validate(formId, fields);
    if (missing.length) {
      return json({ ok: false, error: 'Invalid fields', fields: missing }, 400, origin);
    }

    const ipHash = await sha256Hex(clientIp(request) + '|riva-lead');
    const allowed = await enforceRateLimit(env, ipHash);
    if (!allowed) {
      return json({ ok: false, error: 'Too many requests' }, 429, origin);
    }

    const utms = collectUtms(body);
    const record = {
      id: crypto.randomUUID(),
      created_at: new Date().toISOString(),
      form_id: formId,
      page: clip(body.page, 300),
      plan_interest: clip(body.plan_interest || fields.plan || '', 160),
      campaign_id: clip(body.campaign_id, 64),
      utm_source: utms.utm_source,
      utm_medium: utms.utm_medium,
      utm_campaign: utms.utm_campaign,
      utm_content: utms.utm_content,
      utm_term: utms.utm_term,
      fields_json: JSON.stringify(fields),
      ip_hash: ipHash
    };

    await env.DB.prepare(
      `INSERT INTO leads (
        id, created_at, form_id, page, plan_interest, campaign_id,
        utm_source, utm_medium, utm_campaign, utm_content, utm_term,
        fields_json, ip_hash
      ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
    )
      .bind(
        record.id,
        record.created_at,
        record.form_id,
        record.page,
        record.plan_interest,
        record.campaign_id,
        record.utm_source,
        record.utm_medium,
        record.utm_campaign,
        record.utm_content,
        record.utm_term,
        record.fields_json,
        record.ip_hash
      )
      .run();

    try {
      await sendLeadEmail(env, record);
    } catch (error) {
      console.log(JSON.stringify({ event: 'lead_email_failed', id: record.id, message: String(error && error.message || error) }));
      return json({ ok: false, error: 'Lead saved, email delivery failed', id: record.id }, 502, origin);
    }

    return json({ ok: true, id: record.id }, 200, origin);
  }
};
