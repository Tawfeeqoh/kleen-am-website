/* Shared helpers for the KLEEN AM! email endpoints.
   Email is sent with Resend (https://api.resend.com). The API key lives
   only in the RESEND_API_KEY environment variable on Vercel. It is never
   read from the request, never logged and never sent to the browser. */

var BUSINESS_INBOX = 'tiredtaw@gmail.com';
var BOOKINGS_FROM = 'KLEEN AM Bookings <bookings@kleenam.name.ng>';
var CONTACT_FROM = 'KLEEN AM Website <contact@kleenam.name.ng>';
var INBOX_FROM = 'KLEEN AM Inbox <contact@kleenam.name.ng>';
var CONTACT_EMAIL = 'contact@kleenam.name.ng';
var BUSINESS_PHONE = '+234 907 972 4891';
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

/* ---- Branded email template (matches the design Tawfeeqoh supplied) ----
   Email-safe: table layout, inline styles, hosted PNG logo/badge (Gmail
   strips SVG), system font stack with Montserrat/Nunito first if present. */
var GREEN = '#0B5D3B';
var LIME = '#D9FF4F';
var PALE = '#F0FBD2';
var INK = '#16302a';
var LOGO_URL = 'https://kleenam.name.ng/assets/img/email-logo.png';
var CHECK_URL = 'https://kleenam.name.ng/assets/img/email-check.png';
var HERO_URL = 'https://images.unsplash.com/photo-1586023492125-27b2c045efd7?w=640&q=80&auto=format&fit=crop';
var FONT = "'Montserrat','Nunito',Arial,Helvetica,sans-serif";
var BODY_FONT = "'Nunito',Arial,Helvetica,sans-serif";

function detailRows(rows) {
  var cleanRows = rows.filter(function (r) { return r[1]; });
  return {
    text: cleanRows.map(function (r) { return r[0] + ': ' + r[1]; }).join('\n'),
    html: detailsCard('Details', '', cleanRows)
  };
}

/* rows: [label, value] or [label, valueHtml, true] for pre-built links. */
function detailsCard(title, reference, rows) {
  var cleanRows = rows.filter(function (r) { return r[1]; });
  var cells = cleanRows.map(function (r) {
    var value = r[2] ? r[1] : escapeHtml(r[1]).replace(/\n/g, '<br>');
    return '<td class="ka-cell" width="50%" valign="top" style="padding:8px 14px 8px 0;">' +
      '<div style="font-family:' + BODY_FONT + ';font-size:12px;color:#5a6b63;text-transform:uppercase;letter-spacing:0.6px;">' +
      '<span style="color:' + GREEN + ';">&#9679;</span>&nbsp; ' + escapeHtml(r[0]) + '</div>' +
      '<div style="font-family:' + BODY_FONT + ';font-size:15px;font-weight:bold;color:' + INK + ';padding-top:2px;">' + value + '</div></td>';
  });
  var grid = '';
  for (var i = 0; i < cells.length; i += 2) {
    grid += '<tr>' + cells[i] + (cells[i + 1] || '<td class="ka-cell" width="50%"></td>') + '</tr>';
  }
  var pill = reference
    ? '<td align="right" valign="middle"><span style="display:inline-block;background:' + LIME + ';color:' + GREEN +
      ';font-family:' + FONT + ';font-size:13px;font-weight:bold;padding:6px 14px;border-radius:999px;">' +
      escapeHtml(reference) + '</span></td>'
    : '';
  return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + PALE +
    ';border-radius:14px;margin:18px 0;"><tr><td style="padding:18px 20px;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td valign="middle" style="font-family:' + FONT + ';font-size:18px;font-weight:bold;color:' + GREEN + ';">' +
    escapeHtml(title) + '</td>' + pill + '</tr></table>' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin-top:8px;">' + grid + '</table>' +
    '</td></tr></table>';
}

function stepsAndHelp(steps) {
  var items = (steps || []).map(function (step, i) {
    return '<tr><td valign="top" style="padding:5px 10px 5px 0;"><span style="display:inline-block;width:24px;height:24px;line-height:24px;text-align:center;border-radius:50%;background:' +
      GREEN + ';color:' + LIME + ';font-family:' + FONT + ';font-size:13px;font-weight:bold;">' + (i + 1) + '</span></td>' +
      '<td valign="top" style="padding:6px 0;font-family:' + BODY_FONT + ';font-size:14px;line-height:1.5;color:' + INK + ';">' +
      escapeHtml(step) + '</td></tr>';
  }).join('');
  var stepsPanel = steps && steps.length
    ? '<td class="ka-stack" width="58%" valign="top" style="padding-right:12px;">' +
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + PALE + ';border-radius:14px;">' +
      '<tr><td style="padding:18px 20px;"><div style="font-family:' + FONT + ';font-size:17px;font-weight:bold;color:' + GREEN +
      ';padding-bottom:8px;">What Happens Next?</div>' +
      '<table role="presentation" cellpadding="0" cellspacing="0">' + items + '</table></td></tr></table></td>'
    : '';
  var helpPanel = '<td class="ka-stack" width="' + (stepsPanel ? '42%' : '100%') + '" valign="top">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + GREEN + ';border-radius:14px;">' +
    '<tr><td align="center" style="padding:20px 16px;">' +
    '<div style="font-family:' + FONT + ';font-size:18px;font-weight:bold;color:#ffffff;">Need Help?</div>' +
    '<div style="font-family:' + BODY_FONT + ';font-size:13px;color:#ffffff;padding:6px 0 12px;">Call or WhatsApp us anytime:</div>' +
    '<a href="tel:+2349079724891" style="display:inline-block;background:' + LIME + ';color:' + GREEN + ';font-family:' + FONT +
    ';font-size:15px;font-weight:bold;text-decoration:none;padding:9px 18px;border-radius:999px;">' + BUSINESS_PHONE + '</a>' +
    '<div style="padding-top:10px;"><a href="https://wa.me/2349079724891" style="font-family:' + BODY_FONT +
    ';font-size:13px;color:' + LIME + ';">Chat on WhatsApp</a></div>' +
    '</td></tr></table></td>';
  return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:4px 0 18px;"><tr>' +
    stepsPanel + helpPanel + '</tr></table>';
}

/* opts: headline, introHtml, cardTitle, reference, rows, quoteHtml, steps, hero */
function brandedEmail(opts) {
  var hero = opts.hero === false ? '' :
    '<td class="ka-hero" width="210" valign="top" style="padding-left:16px;">' +
    '<img src="' + HERO_URL + '" width="210" alt="A clean, comfortable living room" style="display:block;width:210px;max-width:100%;height:auto;border-radius:14px;"></td>';
  var card = opts.rows && opts.rows.length ? detailsCard(opts.cardTitle || 'Details', opts.reference || '', opts.rows) : '';
  var quote = opts.quoteHtml
    ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#ffffff;border-left:5px solid ' + LIME +
      ';margin:14px 0;"><tr><td style="padding:12px 16px;font-family:' + BODY_FONT + ';font-size:15px;line-height:1.6;color:' + INK +
      ';white-space:pre-wrap;">' + opts.quoteHtml + '</td></tr></table>'
    : '';
  return '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<style>@media only screen and (max-width:620px){.ka-stack,.ka-cell{display:block!important;width:100%!important;padding-right:0!important;}' +
    '.ka-hero{display:none!important;}.ka-tagline{display:none!important;}.ka-headline{font-size:27px!important;}}</style></head>' +
    '<body style="margin:0;padding:0;background:#E8ECEB;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#E8ECEB;"><tr><td align="center" style="padding:18px 10px;">' +
    '<table role="presentation" width="640" cellpadding="0" cellspacing="0" style="width:640px;max-width:100%;background:#ffffff;border-radius:18px;overflow:hidden;">' +
    /* header */
    '<tr><td style="background:' + GREEN + ';padding:18px 24px;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td valign="middle"><img src="' + LOGO_URL + '" width="250" alt="KLEEN AM! Cleaning Services" style="display:block;width:250px;max-width:100%;height:auto;"></td>' +
    '<td class="ka-tagline" align="right" valign="middle" style="font-family:Georgia,serif;font-style:italic;font-size:15px;color:#ffffff;">A cleaner home. A healthier you.</td>' +
    '</tr></table></td></tr>' +
    /* headline + hero */
    '<tr><td style="padding:24px 24px 4px;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td valign="top">' +
    '<table role="presentation" cellpadding="0" cellspacing="0"><tr>' +
    '<td valign="middle" style="padding-right:14px;"><img src="' + CHECK_URL + '" width="64" height="64" alt="" style="display:block;"></td>' +
    '<td valign="middle" class="ka-headline" style="font-family:' + FONT + ';font-size:32px;line-height:1.15;font-weight:bold;color:' + GREEN + ';">' +
    escapeHtml(opts.headline) + '</td></tr></table>' +
    '<div style="font-family:' + BODY_FONT + ';font-size:15px;line-height:1.65;color:' + INK + ';padding-top:14px;">' + opts.introHtml + '</div>' +
    '</td>' + hero + '</tr></table></td></tr>' +
    '<tr><td style="padding:0 24px;">' + card + quote + stepsAndHelp(opts.steps) + '</td></tr>' +
    /* footer */
    '<tr><td style="background:' + GREEN + ';padding:20px 24px;">' +
    '<div style="font-family:' + FONT + ';font-size:16px;font-weight:bold;font-style:italic;color:#ffffff;">Thank you for trusting KLEEN AM!</div>' +
    '<div style="font-family:' + BODY_FONT + ';font-size:13px;color:#ffffff;padding-top:4px;">The KLEEN AM! Team &middot; We clean am. You enjoy am.</div></td></tr>' +
    '<tr><td style="background:' + LIME + ';padding:12px 24px;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td style="font-family:' + BODY_FONT + ';font-size:13px;font-weight:bold;color:' + GREEN + ';">Cleaner Spaces. Greater Peace of Mind.</td>' +
    '<td align="right"><a href="https://kleenam.name.ng" style="font-family:' + BODY_FONT + ';font-size:13px;font-weight:bold;color:' + GREEN +
    ';text-decoration:none;">kleenam.name.ng</a></td></tr></table></td></tr>' +
    '</table></td></tr></table></body></html>';
}

function emailShell(title, innerHtml) {
  return brandedEmail({ headline: title, introHtml: innerHtml, hero: false, steps: [] });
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
  detailsCard: detailsCard,
  brandedEmail: brandedEmail,
  emailShell: emailShell
};
