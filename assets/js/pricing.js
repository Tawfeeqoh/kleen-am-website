/* KLEEN AM! pricing engine. Reads assets/data/pricing.json at runtime.
   Rules enforced here:
   - Only rates with approved:true are ever shown or calculated.
   - Upholstery never uses bedroom count and has no published price.
   - Office and Move-in/Move-out are quote-only in public UI.
   - Home Complete (12 visits) is custom quotation, no fixed total. */
var KLEEN_PRICING = null;
function loadPricing() {
  return fetch('assets/data/pricing.json').then(function (r) { return r.json(); })
    .then(function (data) { KLEEN_PRICING = data; renderPricingTables(); return data; })
    .catch(function () { /* pricing.json unavailable: calculators show quote message */ });
}
function approvedRates(section) {
  if (!KLEEN_PRICING || !KLEEN_PRICING[section]) return [];
  return (KLEEN_PRICING[section].rates || []).filter(function (r) { return r.approved; });
}
function renderPricingTables() {
  document.querySelectorAll('[data-price-table]').forEach(function (el) {
    var section = el.getAttribute('data-price-table');
    var rates = approvedRates(section);
    if (!rates.length) { el.innerHTML = '<p>Price depends on your space and what you need. Request a quote and we will confirm it before we come.</p>'; return; }
    var html = '<table class="price-table"><thead><tr><th>Property</th><th>Price per visit</th></tr></thead><tbody>';
    rates.forEach(function (r) { html += '<tr><td>' + r.property + '</td><td>' + formatNaira(r.price) + '</td></tr>'; });
    el.innerHTML = html + '</tbody></table>';
  });
  document.querySelectorAll('[data-recurring-table]').forEach(function (el) {
    if (!KLEEN_PRICING || !KLEEN_PRICING.homeCleaning) return;
    var plans = KLEEN_PRICING.homeCleaning.recurring.filter(function (p) { return p.approved; });
    var html = '<table class="price-table"><thead><tr><th>Package</th><th>Visits</th><th>How it is priced</th></tr></thead><tbody>';
    plans.forEach(function (p) {
      html += '<tr><td>' + p.name + '</td><td>' + p.visitsPerWeek + 'x per week (' + p.visitsPerMonth + ' a month)</td><td>' + p.pricing + (p.discountPercent ? ' (' + p.discountPercent + '% off)' : '') + '</td></tr>';
    });
    el.innerHTML = html + '</tbody></table>';
  });
}
/* Home cleaning: single visit price by property key */
function homeSinglePrice(key) {
  var r = approvedRates('homeCleaning').find(function (x) { return x.key === key; });
  return r ? r.price : null;
}
/* Home recurring: total = visitsPerMonth x single rate, less discount. Home Complete returns null (quote). */
function homeRecurringTotal(key, planName) {
  var single = homeSinglePrice(key);
  if (single == null) return null;
  var plan = (KLEEN_PRICING.homeCleaning.recurring || []).find(function (p) { return p.name === planName && p.approved; });
  if (!plan || plan.pricing === 'Custom quotation') return null;
  var gross = single * plan.visitsPerMonth;
  var discount = plan.discountPercent ? Math.round(gross * plan.discountPercent / 100) : 0;
  return { single: single, visits: plan.visitsPerMonth, gross: gross, discount: discount, discountPercent: plan.discountPercent || 0, total: gross - discount, plan: plan };
}
function deepPrice(key) {
  var r = approvedRates('deepCleaning').find(function (x) { return x.key === key; });
  return r ? r.price : null;
}
/* Upholstery: deliberately no price function. Counts are collected for a quote. */
function upholsterySummary(counts) {
  var parts = [];
  if (counts.single) parts.push(counts.single + ' single-seater' + (counts.single > 1 ? 's' : ''));
  if (counts.two) parts.push(counts.two + ' 2-seater' + (counts.two > 1 ? 's' : ''));
  if (counts.three) parts.push(counts.three + ' 3-seater' + (counts.three > 1 ? 's' : ''));
  if (counts.larger) parts.push(counts.larger + ' larger/sectional');
  if (counts.other) parts.push('Other: ' + counts.other);
  return parts.length ? parts.join(', ') : 'No furniture listed';
}
document.addEventListener('DOMContentLoaded', function () {
  loadPricing();
  /* Home calculator */
  var homeCalc = document.getElementById('homeCalc');
  if (homeCalc) {
    var updateHome = function () {
      var key = document.getElementById('calcProperty').value;
      var plan = document.getElementById('calcPlan').value;
      var out = document.getElementById('calcResult');
      if (!key || !plan) { out.innerHTML = '<p>Choose your property size and a package to see the price.</p>'; return; }
      if (plan === 'Single visit') {
        var p = homeSinglePrice(key);
        out.innerHTML = p == null ? '<p>That size is not on the rate card. Request a quote.</p>'
          : '<p>Single visit</p><div class="amount">' + formatNaira(p) + '</div><p>One visit for a ' + key.replace('bed', '-bedroom').replace('studio', 'studio / self-contained') + ' home.</p>';
      } else {
        var t = homeRecurringTotal(key, plan);
        if (!t) { out.innerHTML = '<p><strong>' + plan + '</strong> is priced as a custom quotation. Book and we will confirm the price with you before the first visit.</p>'; return; }
        out.innerHTML = '<p>' + plan + ' &middot; ' + t.visits + ' visits a month</p><div class="amount">' + formatNaira(t.total) + ' / month</div><p>' + t.visits + ' x ' + formatNaira(t.single) + ' = ' + formatNaira(t.gross) + (t.discount ? ' less ' + t.discountPercent + '% (' + formatNaira(t.discount) + ')' : ' (no discount)') + '.</p>';
      }
    };
    document.getElementById('calcProperty').addEventListener('change', updateHome);
    document.getElementById('calcPlan').addEventListener('change', updateHome);
  }
  /* Deep calculator */
  var deepCalc = document.getElementById('deepCalc');
  if (deepCalc) {
    var updateDeep = function () {
      var key = document.getElementById('deepProperty').value;
      var out = document.getElementById('deepResult');
      if (!key) { out.innerHTML = '<p>Choose your property size to see the price.</p>'; return; }
      var p = deepPrice(key);
      out.innerHTML = p == null
        ? '<p>We do not have a fixed deep cleaning rate for that size yet. Book for a quote and we will confirm the price before we come.</p>'
        : '<p>Deep cleaning, one visit</p><div class="amount">' + formatNaira(p) + '</div><p>For a ' + key.replace('bed', '-bedroom') + ' home.</p>';
    };
    document.getElementById('deepProperty').addEventListener('change', updateDeep);
  }
  /* Upholstery quote summary (no price) */
  var uph = document.getElementById('uphCalc');
  if (uph) {
    var updateUph = function () {
      var counts = {
        single: +document.getElementById('uphSingle').value || 0,
        two: +document.getElementById('uphTwo').value || 0,
        three: +document.getElementById('uphThree').value || 0,
        larger: +document.getElementById('uphLarger').value || 0,
        other: document.getElementById('uphOther').value.trim()
      };
      document.getElementById('uphResult').innerHTML = '<p><strong>Your furniture:</strong> ' + upholsterySummary(counts) + '</p><p>Send this list when you book and we will confirm your price before we come. No bedroom count is used for sofa cleaning.</p>';
    };
    ['uphSingle', 'uphTwo', 'uphThree', 'uphLarger', 'uphOther'].forEach(function (id) {
      document.getElementById(id).addEventListener('input', updateUph);
      document.getElementById(id).addEventListener('change', updateUph);
    });
  }
});
