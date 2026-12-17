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
   Email-safe: table layout, inline styles, pre-rendered PNG slices for the
   header wave, hero swoosh, icons and footer leaves (Gmail strips SVG and
   ignores most CSS curves), hosted at kleenam.name.ng/api/email-image. */
var GREEN = '#0B5D3B';
var DGREEN = '#032e18';
var LIME = '#D9FF4F';
var PALE = '#EFFBD0';
var INK = '#16302a';
var IMG = 'https://kleenam.name.ng/api/email-image?img=';
var FONT = "'Montserrat','Nunito',Arial,Helvetica,sans-serif";
var BODY_FONT = "'Nunito',Arial,Helvetica,sans-serif";

function detailRows(rows) {
  var cleanRows = rows.filter(function (r) { return r[1]; });
  return {
    text: cleanRows.map(function (r) { return r[0] + ': ' + r[1]; }).join('\n'),
    html: detailsCard('Details', '', cleanRows)
  };
}

function iconFor(label) {
  var l = String(label).toLowerCase();
  if (/service/.test(l)) return 'ibroom';
  if (/propert|bedroom|premises|furniture|home type/.test(l)) return 'ihouse';
  if (/date/.test(l)) return 'icalendar';
  if (/time/.test(l)) return 'iclock';
  if (/area|address|location/.test(l)) return 'ipin';
  if (/instruction|note|message|detail|subject|frequency|size/.test(l)) return 'ichat';
  if (/name|customer|phone|email/.test(l)) return 'iperson';
  return 'ichat';
}

/* Pale card like the reference: calendar icon + title left, lime reference
   pill right, white inner area, 3 columns of icon rows on desktop that
   stack into single-column rows on mobile. */
function detailsCard(title, reference, rows) {
  var cleanRows = rows.filter(function (r) { return r[1]; });
  var perCol = Math.max(1, Math.ceil(cleanRows.length / 3));
  var cols = [[], [], []];
  cleanRows.forEach(function (r, i) { cols[Math.min(2, Math.floor(i / perCol))].push(r); });
  var colCells = cols.filter(function (c) { return c.length; }).map(function (col, ci) {
    var items = col.map(function (r) {
      var value = r[2] ? r[1] : escapeHtml(r[1]).replace(/\n/g, '<br>');
      return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
        '<td width="32" valign="top" style="padding:7px 7px 7px 0;"><img src="' + IMG + iconFor(r[0]) +
        '" width="27" height="27" alt="" style="display:block;"></td>' +
        '<td valign="top" style="padding:7px 0;">' +
        '<div style="font-family:' + BODY_FONT + ';font-size:13px;color:#41544a;">' + escapeHtml(r[0]) + '</div>' +
        '<div style="font-family:' + BODY_FONT + ';font-size:13.5px;font-weight:bold;line-height:1.4;color:' + INK + ';">' + value + '</div>' +
        '</td></tr></table>';
    }).join('');
    var border = ci > 0 ? 'border-left:1px solid #d8e6c8;' : '';
    return '<td class="ka-col" valign="top" style="' + border + 'padding:4px 12px;">' + items + '</td>';
  }).join('');
  var pill = reference
    ? '<td class="ka-pillcell" align="right" valign="middle" style="padding-left:10px;"><span class="ka-pill" style="display:inline-block;background:' + LIME + ';color:' + DGREEN +
      ';font-family:' + FONT + ';font-size:13px;font-weight:bold;padding:7px 14px;border-radius:999px;white-space:nowrap;">Booking #' +
      escapeHtml(reference) + '</span></td>'
    : '';
  return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + PALE +
    ';border-radius:16px;margin:18px 0 14px;"><tr><td style="padding:16px 16px 8px;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td class="ka-cardicon" width="38" valign="middle"><img src="' + IMG + 'icalendar" width="30" height="30" alt="" style="display:block;"></td>' +
    '<td class="ka-cardtitle" valign="middle" style="font-family:' + FONT + ';font-size:19px;font-weight:bold;color:' + DGREEN + ';white-space:nowrap;">' +
    escapeHtml(title) + '</td>' + pill + '</tr></table></td></tr>' +
    '<tr><td style="padding:0 8px 8px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:12px;">' +
    '<tr>' + colCells + '</tr></table></td></tr></table>';
}

function stepsAndHelp(steps) {
  var items = (steps || []).map(function (step, i) {
    return '<tr><td valign="top" style="padding:6px 12px 6px 0;"><span style="display:inline-block;width:26px;height:26px;line-height:26px;text-align:center;border-radius:50%;background:' +
      DGREEN + ';color:' + LIME + ';font-family:' + FONT + ';font-size:14px;font-weight:bold;">' + (i + 1) + '</span></td>' +
      '<td valign="top" style="padding:8px 0;font-family:' + BODY_FONT + ';font-size:14px;line-height:1.5;color:' + INK + ';">' +
      escapeHtml(step) + '</td></tr>';
  }).join('');
  var stepsPanel = steps && steps.length
    ? '<td class="ka-stack" width="58%" valign="top" style="padding-right:12px;">' +
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + PALE + ';border-radius:16px;">' +
      '<tr><td style="padding:18px 20px;">' +
      '<table role="presentation" cellpadding="0" cellspacing="0"><tr>' +
      '<td valign="middle" style="padding-right:10px;"><img src="' + IMG + 'ibolt" width="24" height="24" alt="" style="display:block;"></td>' +
      '<td valign="middle" style="font-family:' + FONT + ';font-size:18px;font-weight:bold;color:' + DGREEN + ';">What Happens Next?</td>' +
      '</tr></table>' +
      '<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:6px;">' + items + '</table></td></tr></table></td>'
    : '';
  var helpPanel = '<td class="ka-stack" width="' + (stepsPanel ? '42%' : '100%') + '" valign="top">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:' + DGREEN + ';border-radius:16px;">' +
    '<tr><td align="center" style="padding:20px 16px;">' +
    '<img src="' + IMG + 'iheadset" width="46" height="46" alt="" style="display:block;margin:0 auto;">' +
    '<div style="font-family:' + FONT + ';font-size:19px;font-weight:bold;color:#ffffff;padding-top:8px;">Need Help?</div>' +
    '<div style="font-family:' + BODY_FONT + ';font-size:13px;color:#ffffff;padding:5px 0 12px;">Call or WhatsApp us anytime:</div>' +
    '<a href="tel:+2349079724891" style="display:inline-block;background:' + LIME + ';color:' + DGREEN + ';font-family:' + FONT +
    ';font-size:15px;font-weight:bold;text-decoration:none;padding:10px 18px;border-radius:999px;">' +
    '&#9742;&nbsp; ' + BUSINESS_PHONE + '</a>' +
    '<div style="padding-top:10px;"><a href="https://wa.me/2349079724891" style="font-family:' + BODY_FONT +
    ';font-size:13px;color:' + LIME + ';">Chat on WhatsApp</a></div>' +
    '</td></tr></table></td>';
  return '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 6px;"><tr>' +
    stepsPanel + helpPanel + '</tr></table>';
}

/* opts: headline, introHtml, cardTitle, reference, rows, quoteHtml, steps, hero */
function brandedEmail(opts) {
  var hero = opts.hero === false ? '' :
    '<td class="ka-hero" width="238" valign="top" align="right" style="padding:0;">' +
    '<img src="' + IMG + 'hero" width="238" alt="A clean, comfortable living room with a green sofa" style="display:block;width:238px;max-width:100%;height:auto;"></td>';
  var card = opts.rows && opts.rows.length ? detailsCard(opts.cardTitle || 'Details', opts.reference || '', opts.rows) : '';
  var quote = opts.quoteHtml
    ? '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#ffffff;border-left:5px solid ' + LIME +
      ';margin:14px 0;"><tr><td style="padding:12px 16px;font-family:' + BODY_FONT + ';font-size:15px;line-height:1.6;color:' + INK +
      ';white-space:pre-wrap;">' + opts.quoteHtml + '</td></tr></table>'
    : '';
  return '<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<style>@media only screen and (max-width:620px){' +
    /* No double columns on mobile: every section-level cell stacks full width. */
    '.ka-stack,.ka-col,.ka-herotext,.ka-hero,.ka-checkcell,.ka-headline,.ka-cardicon,.ka-cardtitle,.ka-pillcell,.ka-leaves,.ka-thanks,.ka-social,.ka-baricon,.ka-barslogan,.ka-barsite{display:block!important;width:100%!important;max-width:100%!important;box-sizing:border-box!important;border-left:none!important;}' +
    '.ka-stack{padding-right:0!important;padding-bottom:12px!important;}' +
    '.ka-col{padding:4px 12px!important;}' +
    '.ka-herotext{padding-right:0!important;}' +
    '.ka-hero{padding-top:16px!important;text-align:left!important;}.ka-hero img{width:100%!important;max-width:100%!important;height:auto!important;}' +
    '.ka-checkcell{padding-right:0!important;padding-bottom:10px!important;}' +
    '.ka-check{width:64px!important;height:64px!important;}' +
    '.ka-headline{font-size:26px!important;}' +
    '.ka-hdr-d{display:none!important;}.ka-hdr-m{display:block!important;}' +
    '.ka-pad{padding-left:16px!important;padding-right:16px!important;}.ka-wrap{width:100%!important;}.ka-heropad{padding-left:16px!important;padding-right:16px!important;}' +
    '.ka-cardicon{padding-bottom:6px!important;}.ka-cardtitle{font-size:17px!important;white-space:normal!important;}' +
    '.ka-pillcell{text-align:left!important;padding-left:0!important;padding-top:8px!important;}.ka-pill{font-size:12px!important;padding:7px 12px!important;}' +
    '.ka-leaves{padding-bottom:8px!important;}.ka-leaves img{width:56px!important;}' +
    '.ka-thanks{padding-bottom:12px!important;}' +
    '.ka-social{text-align:left!important;white-space:normal!important;}.ka-social img{width:26px!important;height:26px!important;}' +
    '.ka-baricon{padding-bottom:6px!important;}.ka-barslogan{padding-bottom:4px!important;}' +
    '.ka-barsite{text-align:left!important;padding-left:0!important;}' +
    '}</style></head>' +
    '<body style="margin:0;padding:0;background:#E8ECEB;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#E8ECEB;"><tr><td align="center" style="padding:18px 10px;">' +
    '<table class="ka-wrap" role="presentation" width="640" cellpadding="0" cellspacing="0" style="width:640px;max-width:100%;background:#ffffff;border-radius:18px;overflow:hidden;">' +
    /* header banner: real icon | divider | wordmark, tagline right, wave bottom */
    '<tr><td style="padding:0;background:#ffffff;">' +
    '<img class="ka-hdr-d" src="' + IMG + 'header" width="640" alt="KLEEN AM! Cleaning Services. A cleaner home. A healthier you." style="display:block;width:100%;max-width:640px;height:auto;">' +
    '<img class="ka-hdr-m" src="' + IMG + 'headerm" width="640" alt="KLEEN AM! Cleaning Services. A cleaner home. A healthier you." style="display:none;width:100%;max-width:640px;height:auto;">' +
    '</td></tr>' +
    /* headline + hero photo with lime swoosh */
    '<tr><td style="padding:6px 0 0 24px;" class="ka-heropad">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td class="ka-herotext" valign="top" style="padding-right:6px;">' +
    '<table role="presentation" cellpadding="0" cellspacing="0"><tr>' +
    '<td class="ka-checkcell" valign="middle" style="padding-right:14px;"><img class="ka-check" src="' + IMG + 'check" width="92" height="92" alt="" style="display:block;"></td>' +
    '<td valign="middle" class="ka-headline" style="font-family:' + FONT + ';font-size:36px;line-height:1.12;font-weight:bold;color:' + DGREEN + ';">' +
    escapeHtml(opts.headline) + '</td></tr></table>' +
    '<div style="font-family:' + BODY_FONT + ';font-size:15px;line-height:1.65;color:' + INK + ';padding-top:16px;">' + opts.introHtml + '</div>' +
    '</td>' + hero + '</tr></table></td></tr>' +
    '<tr><td style="padding:0 24px;" class="ka-pad">' + card + quote + stepsAndHelp(opts.steps) + '</td></tr>' +
    /* footer wave + thank-you + socials (only live accounts linked) */
    '<tr><td style="padding:8px 0 0;background:#ffffff;"><img src="' + IMG + 'footerwave" width="640" alt="" style="display:block;width:100%;max-width:640px;height:auto;"></td></tr>' +
    '<tr><td style="background:' + DGREEN + ';padding:6px 24px 20px;" class="ka-pad">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td class="ka-leaves" width="86" valign="middle"><img src="' + IMG + 'leaves" width="78" alt="" style="display:block;"></td>' +
    '<td class="ka-thanks" valign="middle">' +
    '<div style="font-family:' + FONT + ';font-size:17px;font-weight:bold;font-style:italic;color:#ffffff;">Thank you for trusting KLEEN AM!</div>' +
    '<div style="font-family:' + BODY_FONT + ';font-size:13px;color:#ffffff;padding-top:5px;">The KLEEN AM! Team &middot; We clean am. You enjoy am.</div></td>' +
    '<td class="ka-social" align="right" valign="middle" style="white-space:nowrap;">' +
    '<a href="https://www.tiktok.com/@kleenamcleaning" style="text-decoration:none;"><img src="' + IMG + 'itiktok" width="30" height="30" alt="KLEEN AM on TikTok" style="display:inline-block;border:2px solid #ffffff;border-radius:50%;padding:4px;"></a>&nbsp;&nbsp;' +
    '<a href="https://kleenam.name.ng" style="text-decoration:none;"><img src="' + IMG + 'iglobe" width="30" height="30" alt="kleenam.name.ng" style="display:inline-block;border:2px solid #ffffff;border-radius:50%;padding:4px;"></a>' +
    '</td></tr></table></td></tr>' +
    /* lime bottom bar */
    '<tr><td style="background:' + LIME + ';padding:13px 24px;" class="ka-pad">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>' +
    '<td class="ka-baricon" width="34" valign="middle"><img src="' + IMG + 'ileaf" width="26" height="26" alt="" style="display:block;"></td>' +
    '<td class="ka-barslogan" valign="middle" style="font-family:' + BODY_FONT + ';font-size:13px;font-weight:bold;color:' + DGREEN + ';">Cleaner Spaces. Greater Peace of Mind.</td>' +
    '<td class="ka-barsite" align="right" valign="middle" style="border-left:1px solid ' + DGREEN + ';padding-left:16px;"><a href="https://kleenam.name.ng" style="font-family:' + BODY_FONT + ';font-size:13px;font-weight:bold;color:' + DGREEN +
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
