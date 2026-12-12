/* Shared helpers for the KLEEN AM! email endpoints.
   Email is sent with Resend (https://api.resend.com). The API key lives
   only in the RESEND_API_KEY environment variable on Vercel. It is never
   read from the request, never logged and never sent to the browser. */

var BUSINESS_INBOX = 'tiredtaw@gmail.com';
var BOOKINGS_FROM = 'KLEEN AM Bookings <bookings@kleenam.name.ng>';
var CONTACT_FROM = 'KLEEN AM Website <contact@kleenam.name.ng>';
var INBOX_FROM = 'KLEEN AM Inbox <contact@kleenam.name.ng>';
var CONTACT_EMAIL = 'contact@kleenam.name.ng';
var BUSINESS_PHONE = '+234 907 982 4891';
var MAX_BODY_BYTES = 32 * 1024;

function sendJson(res, status, body) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.end(JSON.stringify(body));
}

/* Read the raw request body with a size cap. Handlers export
   config.api.bodyParser = false so we always see the raw bytes
   (the inbound webhook needs them untouched for signature checks). */
function readRawBody(req) {
  return new Promise(function (resolve, reject) {
    var chunks = [];
    var size = 0;
    req.on('data', function (chunk) {
      size += chunk.length;
      if (size > MAX_BODY_BYTES) {
        reject(Object.assign(new Error('payload_too_large'), { status: 413 }));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on('end', function () { resolve(Buffer.concat(chunks).toString('utf8')); });
    req.on('error', reject);
  });
}

function parseJson(raw) {
  if (!raw) return null;
  try {
    var value = JSON.parse(raw);
    return value && typeof value === 'object' ? value : null;
  } catch (e) {
    return null;
  }
}

/* Very small in-memory rate limit, per IP. Limits: it resets whenever the
   serverless instance restarts and each instance counts separately, so it
   only slows down casual abuse. It is a speed bump, not real protection. */
var rateBuckets = new Map();
function rateLimited(req, limit, windowMs) {
  var forwarded = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
  var ip = forwarded || (req.socket && req.socket.remoteAddress) || 'unknown';
  var now = Date.now();
  var hits = (rateBuckets.get(ip) || []).filter(function (t) { return now - t < windowMs; });
  hits.push(now);
  rateBuckets.set(ip, hits);
  if (rateBuckets.size > 5000) rateBuckets.clear();
  return hits.length > limit;
}

function clean(value, maxLen) {
  if (value === null || value === undefined) return '';
  return String(value).trim().slice(0, maxLen || 500);
}

function escapeHtml(value) {
  return String(value === null || value === undefined ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function validEmail(value) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value || '');
}

function validNigerianPhone(raw) {
  var p = String(raw || '').replace(/[\s-]/g, '');
  return /^\+234[789][01]\d{8}$/.test(p) || /^0[789][01]\d{8}$/.test(p);
}

/* Send one email through Resend. Returns { ok, status } and never throws.
   Only the HTTP status is logged on failure, never the key or the payload. */
async function sendEmail(message) {
  var key = process.env.RESEND_API_KEY;
  if (!key) return { ok: false, status: 0, error: 'email_not_configured' };
  try {
    var response = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        Authorization: 'Bearer ' + key,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(message)
    });
    if (!response.ok) {
      console.error('Resend send failed with status ' + response.status);
      return { ok: false, status: response.status };
    }
    return { ok: true, status: response.status };
  } catch (e) {
    console.error('Resend send failed: network error');
    return { ok: false, status: 0 };
  }
}

function detailRows(rows) {
  var text = rows
    .filter(function (r) { return r[1]; })
    .map(function (r) { return r[0] + ': ' + r[1]; })
    .join('\n');
  var html = '<table cellpadding="6" cellspacing="0" style="border-collapse:collapse;font-family:Arial,sans-serif;font-size:15px;color:#16302a">' +
    rows
      .filter(function (r) { return r[1]; })
      .map(function (r) {
        return '<tr><th align="left" style="border-bottom:1px solid #e8eceb;padding-right:16px">' +
          escapeHtml(r[0]) + '</th><td style="border-bottom:1px solid #e8eceb">' +
          escapeHtml(r[1]).replace(/\n/g, '<br>') + '</td></tr>';
      })
      .join('') +
    '</table>';
  return { text: text, html: html };
}

function emailShell(title, innerHtml) {
  return '<div style="font-family:Arial,sans-serif;font-size:15px;line-height:1.6;color:#16302a;max-width:560px">' +
    '<div style="background:#0B5D3B;color:#ffffff;padding:18px 22px;border-radius:10px 10px 0 0">' +
    '<strong style="font-size:18px">KLEEN AM!</strong> <span style="color:#D9FF4F">Cleaning Services, Ibadan</span></div>' +
    '<div style="border:1px solid #e8eceb;border-top:none;padding:22px;border-radius:0 0 10px 10px">' +
    '<h2 style="margin:0 0 12px;font-size:19px;color:#0B5D3B">' + escapeHtml(title) + '</h2>' +
    innerHtml +
    '<p style="margin:18px 0 0;color:#5a6b63">We clean am. You enjoy am.<br>' +
    'Call or WhatsApp ' + BUSINESS_PHONE + ' &middot; ' + CONTACT_EMAIL + '</p>' +
    '</div></div>';
}

module.exports = {
  BUSINESS_INBOX: BUSINESS_INBOX,
  BOOKINGS_FROM: BOOKINGS_FROM,
  CONTACT_FROM: CONTACT_FROM,
  INBOX_FROM: INBOX_FROM,
  CONTACT_EMAIL: CONTACT_EMAIL,
  BUSINESS_PHONE: BUSINESS_PHONE,
  sendJson: sendJson,
  readRawBody: readRawBody,
  parseJson: parseJson,
  rateLimited: rateLimited,
  clean: clean,
  escapeHtml: escapeHtml,
  validEmail: validEmail,
  validNigerianPhone: validNigerianPhone,
  sendEmail: sendEmail,
  detailRows: detailRows,
  emailShell: emailShell
};
