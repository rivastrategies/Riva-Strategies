import fs from 'node:fs';
import path from 'node:path';

const root = path.resolve(import.meta.dirname, '..');
const releasePages = [
  'index.html',
  'riva-service-partners/index.html',
  'riva-service-partners/services/index.html',
  'riva-service-partners/growth-platform/index.html',
  'riva-service-partners/management/index.html',
  'riva-pr/index.html',
  'rivahospitality/index.html',
  'riva-reps/index.html',
  'privacy-policy/index.html',
  'press/index.html',
  'terms/index.html',
  'accessibility/index.html',
];
const errors = [];

function fail(file, message) {
  errors.push(`${file}: ${message}`);
}

function resolvePublic(url) {
  const clean = url.split('#')[0].split('?')[0];
  if (!clean || !clean.startsWith('/')) return null;
  const relative = clean.replace(/^\//, '');
  return path.join(root, relative, clean.endsWith('/') ? 'index.html' : '');
}

for (const file of releasePages) {
  const html = fs.readFileSync(path.join(root, file), 'utf8');
  const h1Count = (html.match(/<h1\b/gi) || []).length;
  if (h1Count !== 1) fail(file, `expected one h1, found ${h1Count}`);
  if (!/<meta name="description" content="[^"]{70,}/i.test(html)) fail(file, 'missing a useful meta description');
  if (!/<link rel="canonical" href="https:\/\/rivastrategies\.com\//i.test(html)) fail(file, 'canonical is missing or inconsistent');
  if (/—/.test(html)) fail(file, 'contains an em dash');
  const legalPages = new Set(['privacy-policy/index.html', 'press/index.html', 'terms/index.html', 'accessibility/index.html']);
  if (!legalPages.has(file) && /jordan@rivastrategies\.com/i.test(html)) fail(file, 'contains the retired personal email');
  if (/<(?:script|iframe|noscript)\b[^>]*(?:googletagmanager|metricool|gtag\/js)|googletagmanager\.com\/(?:gtm|ns)|tracker\.metricool\.com\/resources/i.test(html)) fail(file, 'contains an ungated tracker');
  if (!html.includes('/assets/consent.js')) fail(file, 'missing consent loader');
  if (!html.includes('href="/terms/"') || !html.includes('href="/accessibility/"') || !html.includes('data-cookie-settings')) fail(file, 'missing legal footer links');
  if (!html.includes('Skip To Main Content')) fail(file, 'missing skip link');
  if (/\$100M\+|42% Avg|250\+ Systems/i.test(html)) fail(file, 'contains an unverified legacy metric');

  for (const match of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/gi)) {
    try { JSON.parse(match[1]); } catch (error) { fail(file, `invalid JSON-LD: ${error.message}`); }
  }

  for (const match of html.matchAll(/(?:href|src)="([^"]+)"/gi)) {
    const url = match[1];
    if (/^(?:https?:|mailto:|tel:|data:|#)/i.test(url)) continue;
    const target = resolvePublic(url);
    if (target && !fs.existsSync(target)) fail(file, `missing internal target ${url}`);
  }
}

const og = path.join(root, 'assets/v2/og-riva-strategies.jpg');
if (!fs.existsSync(og)) fail('index.html', 'missing social image');
if (fs.existsSync(og) && fs.statSync(og).size > 1_000_000) fail('index.html', 'social image exceeds 1 MB');

const sitemap = fs.readFileSync(path.join(root, 'sitemap.xml'), 'utf8');
for (const required of ['/riva-service-partners/', '/riva-service-partners/services/', '/riva-service-partners/growth-platform/', '/riva-service-partners/management/', '/riva-pr/', '/rivahospitality/', '/riva-reps/', '/privacy-policy/', '/press/', '/terms/', '/accessibility/']) {
  if (!sitemap.includes(`https://rivastrategies.com${required}`)) fail('sitemap.xml', `missing ${required}`);
}

if (errors.length) {
  console.error(errors.join('\n'));
  process.exit(1);
}

console.log(`Release validation passed for ${releasePages.length} indexed pages.`);
