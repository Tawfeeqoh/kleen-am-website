/* POST /api/contact
   Receives an enquiry from the contact form and emails it to the
   business inbox with Resend, plus a short acknowledgement to the
   sender. Until RESEND_API_KEY is set on Vercel this returns
   503 { ok:false, error:'email_not_configured' } so the form can fall
   back to WhatsApp instead of pretending the email went out. */

var shared = require('./_shared');

async function handler(req, res) {
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return shared.sendJson(res, 405, { ok: false, error: 'method_not_allowed' });
  }
  if (shared.rateLimited(req, 10, 10 * 60 * 1000)) {
    return shared.sendJson(res, 429, { ok: false, error: 'too_many_requests' });
  }

  var raw;
  try {
    raw = await shared.readRawBody(req);
  } catch (e) {
    return shared.sendJson(res, e.status || 400, { ok: false, error: 'invalid_payload' });
  }
  var body = shared.parseJson(raw);
  if (!body) return shared.sendJson(res, 400, { ok: false, error: 'invalid_payload' });

  /* Honeypot: real people never see or fill this field. */
  if (shared.clean(body.website, 200)) {
    return shared.sendJson(res, 200, { ok: true });
  }

  var enquiry = {
    name: shared.clean(body.name, 120),
    email: shared.clean(body.email, 160),
    service: shared.clean(body.service, 80),
    subject: shared.clean(body.subject, 200),
    message: shared.clean(body.message, 5000)
  };

  var errors = {};
  if (!enquiry.name) errors.name = 'Please enter your name.';
  if (!enquiry.email || !shared.validEmail(enquiry.email)) {
    errors.email = 'Enter a valid email address.';
  }
  if (!enquiry.message) errors.message = 'Please write your message.';
  if (Object.keys(errors).length) {
    return shared.sendJson(res, 400, { ok: false, error: 'validation_failed', fields: errors });
  }

  if (!process.env.RESEND_API_KEY) {
    return shared.sendJson(res, 503, { ok: false, error: 'email_not_configured' });
  }

  var subject = enquiry.subject || 'Enquiry from kleenam.name.ng';
  var firstName = enquiry.name.split(' ')[0];
  var rowsText = shared.detailRows([
    ['Name', enquiry.name], ['Email', enquiry.email],
    ['Service', enquiry.service || 'General enquiry'], ['Subject', subject]
  ]).text;

  var businessEmail = await shared.sendEmail({
    from: shared.CONTACT_FROM,
    to: [shared.BUSINESS_INBOX],
    reply_to: enquiry.email,
    subject: '[Website enquiry] ' + subject,
    text: 'A new enquiry just came in from the contact form on kleenam.name.ng.\n' +
      'Reply to this email to answer the customer directly.\n\n' +
      rowsText + '\n\nMessage:\n' + enquiry.message + '\n',
    html: shared.brandedEmail({
      headline: 'New Website Enquiry',
      introHtml: '<p style="margin:0;">A new enquiry just came in from the contact form on kleenam.name.ng. ' +
        'Reply to this email to answer the customer directly.</p>',
      cardTitle: 'Enquiry Details',
      rows: [
        ['Name', enquiry.name],
        ['Email', '<a href="mailto:' + shared.escapeHtml(enquiry.email) + '" style="color:#0B5D3B;">' +
          shared.escapeHtml(enquiry.email) + '</a>', true],
        ['Service', enquiry.service || 'General enquiry'],
        ['Subject', subject]
      ],
      quoteHtml: shared.escapeHtml(enquiry.message),
      steps: []
    })
  });
  if (!businessEmail.ok) {
    console.error('Contact enquiry email to business failed');
    return shared.sendJson(res, 502, { ok: false, error: 'email_send_failed' });
  }

  var ackEmail = await shared.sendEmail({
    from: shared.CONTACT_FROM,
    to: [enquiry.email],
    reply_to: shared.CONTACT_EMAIL,
    subject: 'We received your message - KLEEN AM!',
    text: 'Hello ' + firstName + ',\n\n' +
      'Thank you for writing to KLEEN AM! Cleaning Services. We have received your message and we will get back to you as soon as we can.\n\n' +
      'Your message:\n' + enquiry.message + '\n\n' +
      'If it is urgent, call or WhatsApp us on ' + shared.BUSINESS_PHONE + '.\n\n' +
      'KLEEN AM! Cleaning Services, Ibadan\nWe clean am. You enjoy am.\n',
    html: shared.brandedEmail({
      headline: 'Message Received!',
      introHtml: '<p style="margin:0 0 10px;"><strong>Hi ' + shared.escapeHtml(firstName) + ',</strong></p>' +
        '<p style="margin:0;">Thank you for writing to KLEEN AM! Cleaning Services. We have received your message ' +
        'and we will get back to you as soon as we can.</p>',
      cardTitle: 'Your Message',
      rows: [['Service', enquiry.service || 'General enquiry'], ['Subject', subject]],
      quoteHtml: shared.escapeHtml(enquiry.message),
      steps: [
        'We read your message and reply by email.',
        'Need us faster? Call or WhatsApp anytime.',
        'Ready to book? Use the booking form on our website.'
      ]
    })
  });
  if (!ackEmail.ok) {
    console.error('Contact acknowledgement email failed');
  }

  return shared.sendJson(res, 200, { ok: true, acknowledgementSent: ackEmail.ok });
}

module.exports = handler;
module.exports.config = { api: { bodyParser: false } };
