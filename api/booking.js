/* POST /api/booking
   Receives a booking request from the website form and emails it with
   Resend: one email to the business inbox, one acknowledgement to the
   customer. A request is RECEIVED, not confirmed. KLEEN AM confirms by
   phone or WhatsApp.
   Until RESEND_API_KEY is set on Vercel this returns
   503 { ok:false, error:'email_not_configured' } so the form can fall
   back to WhatsApp instead of pretending the email went out. */

var shared = require('./_shared');

var SERVICE_LABELS = {
  home: 'Home Cleaning',
  office: 'Office Cleaning',
  deep: 'Deep Cleaning',
  upholstery: 'Upholstery Cleaning',
  move: 'Move-in / Move-out Cleaning'
};

function todayInLagos() {
  return new Intl.DateTimeFormat('en-CA', { timeZone: 'Africa/Lagos' }).format(new Date());
}

function generateReference() {
  var chars = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789';
  var out = '';
  for (var i = 0; i < 6; i++) out += chars[Math.floor(Math.random() * chars.length)];
  return 'KLN-' + new Date().getFullYear() + '-' + out;
}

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

  var booking = {
    reference: shared.clean(body.reference, 20),
    name: shared.clean(body.name, 120),
    phone: shared.clean(body.phone, 30),
    email: shared.clean(body.email, 160),
    service: shared.clean(body.service, 40),
    area: shared.clean(body.area || body.location, 160),
    date: shared.clean(body.date, 20),
    time: shared.clean(body.time, 60),
    details: shared.clean(body.details, 1000),
    notes: shared.clean(body.notes || body.instructions, 2000)
  };

  var errors = {};
  if (!booking.name) errors.name = 'Please enter your full name.';
  if (!booking.phone || !shared.validNigerianPhone(booking.phone)) {
    errors.phone = 'Enter a valid Nigerian phone number.';
  }
  if (!booking.email || !shared.validEmail(booking.email)) {
    errors.email = 'Enter a valid email address.';
  }
  if (!SERVICE_LABELS[booking.service]) errors.service = 'Please choose a service.';
  if (!booking.area) errors.area = 'Please tell us your area in Ibadan.';
  if (!/^\d{4}-\d{2}-\d{2}$/.test(booking.date)) {
    errors.date = 'Please choose a preferred date.';
  } else if (booking.date < todayInLagos()) {
    errors.date = 'That date has passed. Choose today or a future date.';
  }
  if (!booking.time) errors.time = 'Please choose a preferred time.';
  if (booking.reference && !/^KLN-\d{4}-[A-Z0-9]{6}$/.test(booking.reference)) {
    errors.reference = 'Invalid booking reference.';
  }
  if (Object.keys(errors).length) {
    return shared.sendJson(res, 400, { ok: false, error: 'validation_failed', fields: errors });
  }
  if (!booking.reference) booking.reference = generateReference();

  if (!process.env.RESEND_API_KEY) {
    return shared.sendJson(res, 503, { ok: false, error: 'email_not_configured' });
  }

  var label = SERVICE_LABELS[booking.service];
  var firstName = booking.name.split(' ')[0];
  /* details arrives as "Property: Flat; Bedrooms: 2" style text */
  var detailPairs = booking.details.split(';').map(function (part) {
    var idx = part.indexOf(':');
    return idx > 0 ? [part.slice(0, idx).trim(), part.slice(idx + 1).trim()] : ['Details', part.trim()];
  }).filter(function (r) { return r[1]; });
  var prettyDate = booking.date;
  try {
    prettyDate = new Intl.DateTimeFormat('en-GB', { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' })
      .format(new Date(booking.date + 'T12:00:00Z'));
  } catch (e) { /* keep ISO date */ }
  var customerRows = [['Service', label]].concat(detailPairs, [
    ['Date', prettyDate],
    ['Time', booking.time],
    ['Area', booking.area + ', Ibadan'],
    ['Special Instructions', booking.notes]
  ]);
  var phoneDigits = booking.phone.replace(/\D/g, '').replace(/^0/, '234');
  var businessRows = [
    ['Customer', booking.name],
    ['Phone', '<a href="tel:+' + phoneDigits + '" style="color:#0B5D3B;">' + shared.escapeHtml(booking.phone) + '</a>' +
      ' &middot; <a href="https://wa.me/' + phoneDigits + '" style="color:#0B5D3B;">WhatsApp</a>', true],
    ['Email', '<a href="mailto:' + shared.escapeHtml(booking.email) + '" style="color:#0B5D3B;">' +
      shared.escapeHtml(booking.email) + '</a>', true]
  ].concat(customerRows);
  var rowsText = shared.detailRows([['Reference', booking.reference]].concat(
    [['Name', booking.name], ['Phone', booking.phone], ['Email', booking.email], ['Service', label],
     ['Area', booking.area], ['Preferred date', booking.date], ['Preferred time', booking.time],
     ['Details', booking.details], ['Notes', booking.notes]])).text;

  var businessEmail = await shared.sendEmail({
    from: shared.BOOKINGS_FROM,
    to: [shared.BUSINESS_INBOX],
    reply_to: booking.email,
    subject: 'New booking request ' + booking.reference + ': ' + label + ' on ' + booking.date,
    text: 'A new booking request just came in on kleenam.name.ng.\n' +
      'This request is received, not yet confirmed. Please call or WhatsApp the customer to confirm the price, date and time.\n\n' +
      rowsText + '\n',
    html: shared.brandedEmail({
      headline: 'New Booking Request',
      introHtml: '<p style="margin:0;">A new booking request just came in on kleenam.name.ng. This request is <strong>received, not yet confirmed</strong>. ' +
        'Please call or WhatsApp the customer to confirm the price, date and time.</p>',
      cardTitle: 'Booking Details',
      reference: booking.reference,
      rows: businessRows,
      steps: []
    })
  });
  if (!businessEmail.ok) {
    console.error('Booking email to business failed for reference ' + booking.reference);
    return shared.sendJson(res, 502, { ok: false, error: 'email_send_failed' });
  }

  var customerEmail = await shared.sendEmail({
    from: shared.BOOKINGS_FROM,
    to: [booking.email],
    reply_to: shared.CONTACT_EMAIL,
    subject: 'We received your booking request ' + booking.reference + ' - KLEEN AM!',
    text: 'Hello ' + firstName + ',\n\n' +
      'Thank you for choosing KLEEN AM! We have received your booking request and your reference is ' + booking.reference + '.\n' +
      'This request is received, not yet confirmed. KLEEN AM will confirm by phone or WhatsApp on ' + booking.phone + ' before the visit, including the final price.\n\n' +
      'Here is what you sent us:\n' + rowsText + '\n\n' +
      'If anything needs to change, call or WhatsApp us on ' + shared.BUSINESS_PHONE + ' and mention your reference.\n\n' +
      'KLEEN AM! Cleaning Services, Ibadan\nWe clean am. You enjoy am.\n',
    html: shared.brandedEmail({
      headline: 'Booking Request Received!',
      introHtml: '<p style="margin:0 0 10px;"><strong>Hi ' + shared.escapeHtml(firstName) + ',</strong></p>' +
        '<p style="margin:0 0 10px;">Thank you for choosing KLEEN AM! We have received your booking request.</p>' +
        '<p style="margin:0;">This request is <strong>received, not yet confirmed</strong>. We will call or WhatsApp you on ' +
        shared.escapeHtml(booking.phone) + ' shortly to confirm everything, including the final price.</p>',
      cardTitle: 'Booking Details',
      reference: booking.reference,
      rows: customerRows,
      steps: [
        'We call or WhatsApp you to confirm your booking.',
        'Our team arrives at the agreed time.',
        'Reach out anytime if you need to change anything.'
      ]
    })
  });
  if (!customerEmail.ok) {
    console.error('Booking acknowledgement to customer failed for reference ' + booking.reference);
  }

  return shared.sendJson(res, 200, {
    ok: true,
    reference: booking.reference,
    customerEmailSent: customerEmail.ok
  });
}

module.exports = handler;
module.exports.config = { api: { bodyParser: false } };
