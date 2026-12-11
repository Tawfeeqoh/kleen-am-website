/* KLEEN AM! booking system.
   Storage today: localStorage (per browser). Supabase-ready: if
   window.KLEEN_SUPABASE.url and anonKey are set, we also POST to the
   Supabase REST endpoint (table: bookings). A submitted request is
   RECEIVED, not confirmed. KLEEN AM confirms by phone or WhatsApp. */
var WHATSAPP_NUMBER = '2349079824891';
var CONTACT_EMAIL = 'contact@kleenam.name.ng';
var STORE_KEY = 'kleenam_bookings_v1';

function getBookings() { try { return JSON.parse(localStorage.getItem(STORE_KEY) || '[]'); } catch (e) { return []; } }
function saveBookings(list) { localStorage.setItem(STORE_KEY, JSON.stringify(list)); }
function generateReference() {
  var chars = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', out = '';
  for (var i = 0; i < 6; i++) out += chars[Math.floor(Math.random() * chars.length)];
  return 'KLN-' + new Date().getFullYear() + '-' + out;
}
function validNigerianPhone(raw) {
  var p = (raw || '').replace(/[\s-]/g, '');
  return /^\+234[789][01]\d{8}$/.test(p) || /^0[789][01]\d{8}$/.test(p);
}
function normalisePhone(raw) {
  var p = (raw || '').replace(/[\s-]/g, '');
  if (p.indexOf('+234') === 0) return p;
  if (p.charAt(0) === '0') return '+234' + p.slice(1);
  return p;
}
function showError(input, msg) {
  if (!input) return;
  input.classList.add('invalid');
  var err = document.querySelector('[data-error-for="' + input.id + '"]');
  if (err) { err.textContent = msg; err.classList.add('show'); }
}
function clearError(input) {
  if (!input) return;
  input.classList.remove('invalid');
  var err = document.querySelector('[data-error-for="' + input.id + '"]');
  if (err) err.classList.remove('show');
}
function serviceLabel(v) {
  var map = { home: 'Home Cleaning', office: 'Office Cleaning', deep: 'Deep Cleaning', upholstery: 'Upholstery Cleaning', move: 'Move-in / Move-out Cleaning' };
  return map[v] || v;
}
function bookingSummaryText(b) {
  var lines = ['Hello KLEEN AM!, I just sent a booking request on kleenam.name.ng.',
    'Reference: ' + b.reference, 'Name: ' + b.name, 'Phone: ' + b.phone,
    'Service: ' + serviceLabel(b.service), 'Area: ' + b.area,
    'Date: ' + b.date + ' at ' + b.time];
  if (b.details) lines.push('Details: ' + b.details);
  if (b.notes) lines.push('Notes: ' + b.notes);
  lines.push('Please confirm my booking. Thank you.');
  return lines.join('\n');
}
function trySupabaseInsert(booking) {
  var cfg = window.KLEEN_SUPABASE || {};
  if (!cfg.url || !cfg.anonKey) return Promise.resolve({ skipped: true });
  return fetch(cfg.url.replace(/\/$/, '') + '/rest/v1/bookings', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', apikey: cfg.anonKey, Authorization: 'Bearer ' + cfg.anonKey, Prefer: 'return=minimal' },
    body: JSON.stringify(booking)
  }).then(function (r) { return { ok: r.ok, status: r.status }; })
    .catch(function () { return { ok: false, error: 'network' }; });
}
/* Service panels use suffixed IDs (deep: ...2, move: ...3). pick() reads the
   panel for the selected service first, then falls back to the base ID. */
function pick() {
  for (var i = 0; i < arguments.length; i++) {
    var el = document.getElementById(arguments[i]);
    if (el && el.value.trim()) return el.value.trim();
  }
  return '';
}
function pickEl() {
  for (var i = 0; i < arguments.length; i++) {
    var el = document.getElementById(arguments[i]);
    if (el) return el;
  }
  return null;
}
function collectDetails(service) {
  var g = function (id) { var el = document.getElementById(id); return el ? el.value.trim() : ''; };
  var n = function (id) { var el = document.getElementById(id); return el ? (+el.value || 0) : 0; };
  if (service === 'home') return 'Property: ' + g('fPropertyType') + '; Bedrooms: ' + g('fBedrooms') + (g('fSizeHome') ? '; Approx size: ' + g('fSizeHome') + ' m2' : '');
  if (service === 'deep') return 'Property: ' + pick('fPropertyType2', 'fPropertyType') + '; Bedrooms: ' + pick('fBedrooms2', 'fBedrooms') + '; Condition: ' + pick('fCondition', 'fCondition2') + (g('fSizeDeep') ? '; Approx size: ' + g('fSizeDeep') + ' m2' : '') + (g('fSpecial') ? '; Special requirements: ' + g('fSpecial') : '');
  if (service === 'office') return 'Premises: ' + g('fPremisesType') + '; Approx size: ' + (g('fApproxSize') || 'not given') + '; Frequency: ' + g('fFrequency') + (g('fRequirements') ? '; Requirements: ' + g('fRequirements') : '');
  if (service === 'upholstery') {
    var parts = [];
    if (n('fSingle')) parts.push(n('fSingle') + ' single-seater(s)');
    if (n('fTwo')) parts.push(n('fTwo') + ' 2-seater(s)');
    if (n('fThree')) parts.push(n('fThree') + ' 3-seater(s)');
    if (n('fLarger')) parts.push(n('fLarger') + ' larger/sectional');
    if (g('fOtherFurniture')) parts.push('Other: ' + g('fOtherFurniture'));
    return parts.length ? parts.join(', ') : 'No furniture listed';
  }
  if (service === 'move') return 'Type: ' + g('fMoveType') + '; Property: ' + pick('fPropertyType3', 'fPropertyType') + '; Bedrooms: ' + pick('fBedrooms3', 'fBedrooms') + '; Condition: ' + pick('fCondition2', 'fCondition') + (g('fSizeMove') ? '; Approx size: ' + g('fSizeMove') + ' m2' : '');
  return '';
}

document.addEventListener('DOMContentLoaded', function () {
  var form = document.getElementById('bookingForm');
  if (!form) return;
  /* Date: no past dates */
  var dateInput = document.getElementById('fDate');
  var today = new Date(); var iso = today.toISOString().slice(0, 10);
  dateInput.min = iso;
  /* Service picker buttons */
  var serviceSelect = document.getElementById('fService');
  var pickerBtns = document.querySelectorAll('.service-pick button');
  function setService(v) {
    serviceSelect.value = v;
    pickerBtns.forEach(function (b) { b.classList.toggle('selected', b.getAttribute('data-service') === v); });
    document.querySelectorAll('.cond-fields').forEach(function (el) { el.classList.remove('show'); });
    var panel = document.getElementById('cond-' + v);
    if (panel) panel.classList.add('show');
    /* Pre-select from URL ?service= */
    var est = document.getElementById('estimateBox');
    if (est) {
      if (v === 'home' || v === 'deep') est.innerHTML = '<p>See the price calculator on the <a href="' + (v === 'home' ? 'home-cleaning.html' : 'deep-cleaning.html') + '">service page</a> before you book, or ask us to confirm the price when we call you.</p>';
      else if (v === 'upholstery' || v === 'office' || v === 'move') est.innerHTML = '<p>This service is priced by quote. Tell us about your space or furniture below and we will confirm your price before the visit. No payment is taken now.</p>';
    }
  }
  pickerBtns.forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); setService(b.getAttribute('data-service')); }); });
  serviceSelect.addEventListener('change', function () { setService(serviceSelect.value); });
  /* Preselect from URL */
  var params = new URLSearchParams(window.location.search);
  setService(params.get('service') || 'home');
  /* Live clear errors */
  form.querySelectorAll('input,select,textarea').forEach(function (el) {
    el.addEventListener('input', function () { clearError(el); });
    el.addEventListener('change', function () { clearError(el); });
  });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var formErr = document.getElementById('formError');
    formErr.classList.remove('show');
    var ok = true;
    var req = function (id, msg) {
      var el = document.getElementById(id);
      if (!el.value.trim()) { showError(el, msg); ok = false; }
      return el;
    };
    req('fName', 'Please enter your full name.');
    var phoneEl = req('fPhone', 'Please enter your phone number.');
    if (phoneEl.value.trim() && !validNigerianPhone(phoneEl.value.trim())) { showError(phoneEl, 'Enter a valid Nigerian number, e.g. 0907 982 4891 or +234 907 982 4891.'); ok = false; }
    var emailEl = req('fEmail', 'Please enter your email.');
    if (emailEl.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailEl.value.trim())) { showError(emailEl, 'That email does not look right. Check it and try again.'); ok = false; }
    req('fService', 'Please choose a service.');
    req('fArea', 'Please tell us your area in Ibadan, e.g. Bodija, Akobo, Ring Road.');
    var dEl = req('fDate', 'Please choose a preferred date.');
    if (dEl.value && dEl.value < iso) { showError(dEl, 'That date has passed. Choose today or a future date.'); ok = false; }
    req('fTime', 'Please choose a preferred time.');
    /* Conditional required fields (service-specific panel IDs) */
    var svc = serviceSelect.value;
    var reqPick = function (ids, msg) {
      var el = pickEl.apply(null, ids);
      if (!el || !el.value.trim()) { showError(el, msg); ok = false; }
    };
    if (svc === 'home') { req('fPropertyType', 'Please choose the property type.'); req('fBedrooms', 'Please choose the number of bedrooms.'); }
    if (svc === 'deep') { reqPick(['fPropertyType2', 'fPropertyType'], 'Please choose the property type.'); reqPick(['fBedrooms2', 'fBedrooms'], 'Please choose the number of bedrooms.'); reqPick(['fCondition', 'fCondition2'], 'Please tell us the condition of the property.'); }
    if (svc === 'move') { reqPick(['fPropertyType3', 'fPropertyType'], 'Please choose the property type.'); reqPick(['fBedrooms3', 'fBedrooms'], 'Please choose the number of bedrooms.'); reqPick(['fCondition2', 'fCondition'], 'Please tell us the condition of the property.'); req('fMoveType', 'Please choose move-in or move-out.'); }
    if (svc === 'office') { req('fPremisesType', 'Please choose the premises type.'); req('fFrequency', 'Please choose how often you want cleaning.'); }
    if (svc === 'upholstery') {
      var total = (+document.getElementById('fSingle').value || 0) + (+document.getElementById('fTwo').value || 0) + (+document.getElementById('fThree').value || 0) + (+document.getElementById('fLarger').value || 0);
      if (!total && !document.getElementById('fOtherFurniture').value.trim()) {
        formErr.textContent = 'For upholstery cleaning, tell us how many sofas or chairs you have, or describe the other furniture.';
        formErr.classList.add('show'); ok = false;
      }
    }
    if (!ok) { formErr.textContent = formErr.textContent || 'Please fix the fields marked above and try again.'; if (!formErr.classList.contains('show')) formErr.classList.add('show'); formErr.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }

    var submitBtn = document.getElementById('submitBooking');
    submitBtn.disabled = true; submitBtn.textContent = 'Sending your request...';
    var booking = {
      reference: generateReference(), name: document.getElementById('fName').value.trim(),
      phone: normalisePhone(document.getElementById('fPhone').value.trim()),
      email: document.getElementById('fEmail').value.trim(), service: svc,
      area: document.getElementById('fArea').value.trim(),
      date: document.getElementById('fDate').value, time: document.getElementById('fTime').value,
      details: collectDetails(svc), notes: document.getElementById('fNotes').value.trim(),
      status: 'Received', created_at: new Date().toISOString(), source: 'website'
    };
    /* Duplicate protection: same phone + service + date within 10 minutes */
    var existing = getBookings();
    var dup = existing.find(function (b) {
      return b.phone === booking.phone && b.service === booking.service && b.date === booking.date &&
        (Date.now() - new Date(b.created_at).getTime()) < 10 * 60 * 1000;
    });
    if (dup) {
      submitBtn.disabled = false; submitBtn.textContent = 'Confirm Booking';
      formErr.textContent = 'This booking was already sent a few minutes ago (reference ' + dup.reference + '). If you need to change anything, call or WhatsApp us on +234 907 982 4891.';
      formErr.classList.add('show'); return;
    }
    existing.push(booking); saveBookings(existing);
    trySupabaseInsert(booking).finally(function () {
      var wa = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(bookingSummaryText(booking));
      var mail = 'mailto:' + CONTACT_EMAIL + '?subject=' + encodeURIComponent('Booking request ' + booking.reference + ' - ' + serviceLabel(svc)) + '&body=' + encodeURIComponent(bookingSummaryText(booking));
      document.getElementById('bookingFormWrap').style.display = 'none';
      var conf = document.getElementById('bookingConfirmation');
      document.getElementById('confRef').textContent = booking.reference;
      document.getElementById('confSummary').innerHTML =
        '<tr><th>Name</th><td>' + booking.name + '</td></tr>' +
        '<tr><th>Service</th><td>' + serviceLabel(svc) + '</td></tr>' +
        '<tr><th>Area</th><td>' + booking.area + '</td></tr>' +
        '<tr><th>Date and time</th><td>' + booking.date + ' at ' + booking.time + '</td></tr>' +
        '<tr><th>Details</th><td>' + (booking.details || 'None') + '</td></tr>' +
        (booking.notes ? '<tr><th>Notes</th><td>' + booking.notes + '</td></tr>' : '');
      document.getElementById('confWhatsApp').href = wa;
      document.getElementById('confEmail').href = mail;
      conf.style.display = 'block';
      conf.scrollIntoView({ behavior: 'smooth' });
    });
  });
  /* Contact form (contact.html) */
  var cform = document.getElementById('contactForm');
  if (cform) {
    cform.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = document.getElementById('cName').value.trim();
      var email = document.getElementById('cEmail').value.trim();
      var msg = document.getElementById('cMessage').value.trim();
      if (!name || !email || !msg || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        document.getElementById('contactError').style.display = 'block'; return;
      }
      var list = getBookings(); /* reuse local store for enquiries, flagged as enquiry */
      var enquiry = { reference: generateReference(), name: name, email: email, service: document.getElementById('cService').value, area: 'Enquiry (contact form)', date: '', time: '', details: 'Subject: ' + document.getElementById('cSubject').value.trim(), notes: msg, status: 'Received', created_at: new Date().toISOString(), source: 'contact-form' };
      list.push(enquiry); saveBookings(list);
      var body = 'Name: ' + name + '\nEmail: ' + email + '\nService: ' + enquiry.service + '\n\n' + msg;
      document.getElementById('contactWhatsApp').href = 'https://wa.me/' + WHATSAPP_NUMBER + '?text=' + encodeURIComponent(body);
      document.getElementById('contactEmailLink').href = 'mailto:' + CONTACT_EMAIL + '?subject=' + encodeURIComponent(document.getElementById('cSubject').value.trim() || 'Enquiry from website') + '&body=' + encodeURIComponent(body);
      cform.style.display = 'none';
      document.getElementById('contactConfirmation').style.display = 'block';
    });
  }
});
