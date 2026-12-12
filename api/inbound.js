/* POST /api/inbound
   Resend receiving webhook. Register this URL in Resend under
   Webhooks, subscribed to the email.received event:
     https://kleenam.name.ng/api/inbound
   The webhook only carries metadata, so we fetch the full message from
   GET https://api.resend.com/emails/receiving/{email_id} and forward it
   to the business inbox, with reply-to set to the original sender.
   Reading received mail needs a Resend API key with Full access.
   If RESEND_WEBHOOK_SECRET is set, the Svix signature is verified and
   bad signatures are rejected. Set it as soon as the webhook exists. */

var crypto = require('crypto');
var shared = require('./_shared');

function verifySvixSignature(req, rawBody) {
  var secret = process.env.RESEND_WEBHOOK_SECRET;
  if (!secret) {
    console.warn('RESEND_WEBHOOK_SECRET is not set, inbound webhook signature not verified');
    return true;
  }
  var id = req.headers['svix-id'];
  var timestamp = req.headers['svix-timestamp'];
  var signatureHeader = req.headers['svix-signature'];
  if (!id || !timestamp || !signatureHeader) return false;
  var ageSeconds = Math.abs(Date.now() / 1000 - Number(timestamp));
  if (!Number.isFinite(ageSeconds) || ageSeconds > 5 * 60) return false;

  var secretBytes = Buffer.from(secret.replace(/^whsec_/, ''), 'base64');
  var signedContent = id + '.' + timestamp + '.' + rawBody;
  var expected = crypto.createHmac('sha256', secretBytes).update(signedContent).digest('base64');
  var expectedBuffer = Buffer.from(expected);

  return String(signatureHeader).split(' ').some(function (part) {
    var pieces = part.split(',');
    var candidate = pieces.length > 1 ? pieces[1] : pieces[0];
    var candidateBuffer = Buffer.from(candidate || '');
    return candidateBuffer.length === expectedBuffer.length &&
      crypto.timingSafeEqual(candidateBuffer, expectedBuffer);
  });
}

function extractEmailAddress(value) {
  var match = String(value || '').match(/<([^>]+)>/);
  var address = match ? match[1].trim() : String(value || '').trim();
  return shared.validEmail(address) ? address : '';
}

function asText(value) {
  if (Array.isArray(value)) return value.join(', ');
  return value === null || value === undefined ? '' : String(value);
}

async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return shared.sendJson(res, 405, { ok: false, error: 'method_not_allowed' });
  }

  var raw;
  try {
    raw = await shared.readRawBody(req);
  } catch (e) {
    return shared.sendJson(res, e.status || 400, { ok: false, error: 'invalid_payload' });
  }

  if (!verifySvixSignature(req, raw)) {
    return shared.sendJson(res, 401, { ok: false, error: 'invalid_signature' });
  }

  var event = shared.parseJson(raw);
  if (!event) return shared.sendJson(res, 400, { ok: false, error: 'invalid_payload' });
  if (event.type !== 'email.received') {
    return shared.sendJson(res, 200, { ok: true, ignored: event.type || 'unknown' });
  }

  var key = process.env.RESEND_API_KEY;
  if (!key) {
    /* 503 so Resend retries later instead of dropping the message. */
    return shared.sendJson(res, 503, { ok: false, error: 'email_not_configured' });
  }

  var data = event.data || {};
  var emailId = data.email_id || data.id || '';
  if (!emailId) return shared.sendJson(res, 400, { ok: false, error: 'missing_email_id' });

  var received;
  try {
    var response = await fetch(
      'https://api.resend.com/emails/receiving/' + encodeURIComponent(emailId),
      { headers: { Authorization: 'Bearer ' + key } }
    );
    if (!response.ok) {
      console.error('Fetching received email failed with status ' + response.status);
      return shared.sendJson(res, 502, { ok: false, error: 'fetch_received_failed' });
    }
    received = await response.json();
  } catch (e) {
    console.error('Fetching received email failed: network error');
    return shared.sendJson(res, 502, { ok: false, error: 'fetch_received_failed' });
  }

  /* Field names coded defensively, the API shape may vary slightly. */
  var mail = received.data && typeof received.data === 'object' ? received.data : received;
  var from = asText(mail.from || data.from);
  var to = asText(mail.to || data.to);
  var subject = asText(mail.subject || data.subject) || '(no subject)';
  var textBody = asText(mail.text || mail.text_body || '');
  var htmlBody = asText(mail.html || mail.html_body || '');
  var date = asText(mail.created_at || mail.date || (mail.headers && mail.headers.date) || event.created_at);
  var attachments = Array.isArray(mail.attachments) ? mail.attachments
    : (Array.isArray(data.attachments) ? data.attachments : []);
  var senderAddress = extractEmailAddress(from);

  /* Loop protection: never forward mail that came from our own domain. */
  if (senderAddress && /@kleenam\.name\.ng$/i.test(senderAddress)) {
    return shared.sendJson(res, 200, { ok: true, skipped: 'own_domain' });
  }

  var attachmentNote = '';
  if (attachments.length) {
    var names = attachments.map(function (a) {
      return asText(a && (a.filename || a.name)) || 'attachment';
    }).join(', ');
    attachmentNote = 'This email has ' + attachments.length + ' attachment(s): ' + names +
      '. Open Resend, Emails, Receiving to download them.';
  }

  var headerText = 'New email received at kleenam.name.ng.\n' +
    'Reply to this email to answer the sender directly.\n\n' +
    'From: ' + from + '\nTo: ' + to + (date ? '\nDate: ' + date : '') +
    '\nSubject: ' + subject + '\n' +
    (attachmentNote ? attachmentNote + '\n' : '') + '\n---\n\n';
  var headerHtml = '<p>New email received at kleenam.name.ng. Reply to this email to answer the sender directly.</p>' +
    shared.detailRows([
      ['From', from],
      ['To', to],
      ['Date', date],
      ['Subject', subject],
      ['Attachments', attachmentNote]
    ]).html + '<hr style="border:none;border-top:1px solid #e8eceb;margin:16px 0">';

  var forwarded = await shared.sendEmail({
    from: shared.INBOX_FROM,
    to: [shared.BUSINESS_INBOX],
    reply_to: senderAddress || shared.CONTACT_EMAIL,
    subject: '[contact@kleenam.name.ng] ' + subject,
    text: headerText + (textBody || '(This email had no plain-text body. Check Resend, Emails, Receiving for the original.)') + '\n',
    html: shared.emailShell('Email received at kleenam.name.ng',
      headerHtml + (htmlBody || '<p style="white-space:pre-wrap">' + shared.escapeHtml(textBody) + '</p>'))
  });
  if (!forwarded.ok) {
    return shared.sendJson(res, 502, { ok: false, error: 'forward_failed' });
  }

  return shared.sendJson(res, 200, { ok: true, forwarded: true });
}

module.exports = handler;
module.exports.config = { api: { bodyParser: false } };
