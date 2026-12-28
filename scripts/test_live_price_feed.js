const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const source = fs.readFileSync("assets/live-price-feed.js", "utf8");

function jalaliDate(date) {
  const parts = new Intl.DateTimeFormat("en-US-u-ca-persian-nu-latn", {
    timeZone: "Asia/Tehran", year: "numeric", month: "2-digit", day: "2-digit"
  }).formatToParts(date);
  const values = Object.fromEntries(parts.map(part => [part.type, part.value]));
  return values.year + "/" + values.month.padStart(2, "0") + "/" + values.day.padStart(2, "0");
}

async function evaluateFeed(publishedDate, updatedAt, price = 122000, rowDate = publishedDate, rowVerifiedToday = false, family = "میلگرد", sourceType = null, feedVerifiedToday = true) {
  const priceCell = { textContent: "", title: "", classList: { add() {}, remove() {} }, setAttribute() {} };
  const status = { textContent: "" };
  const row = {
    getAttribute(name) { return name === "data-price-family" ? family : ""; },
    querySelector(selector) { return selector === ".quote" ? priceCell : status; }
  };
  const anchor = { meta: null, prepend(element) { this.meta = element; } };
  const document = {
    querySelectorAll(selector) { return selector === "tr[data-price-family]" ? [row] : []; },
    createElement() { return { className: "", textContent: "", remove() {} }; },
    querySelector() { return anchor; }
  };
  const data = {
    published_date: publishedDate, updated_at_utc: updatedAt, currency: "تومان", unit: "کیلوگرم",
    source_type: sourceType, verified_today: feedVerifiedToday,
    rows: [{ raw: [family, family === "میلگرد" ? "میلگرد آجدار" : family], price, price_date: rowDate, verified_today: rowVerifiedToday }]
  };
  vm.runInNewContext(source, {
    document, fetch: async () => ({ ok: true, json: async () => data }),
    Date, Intl, console
  });
  await new Promise(resolve => setTimeout(resolve, 0));
  return { status: status.textContent, title: priceCell.title, price: priceCell.textContent, meta: anchor.meta ? anchor.meta.textContent : "" };
}

(async () => {
  const now = new Date();
  const today = jalaliDate(now);
  const oldDay = jalaliDate(new Date(now.getTime() - 48 * 60 * 60 * 1000));
  const fresh = await evaluateFeed(today, now.toISOString());
  assert.match(fresh.status, /نرخ پایه/);
  assert.match(fresh.title, /تأیید نهایی/);
  assert.match(fresh.price, /۱۲۲|122/);

  // A carry-forward feed can display its same-day reference rate without claiming it was reverified today.
  const carryForward = await evaluateFeed(
    today, new Date(now.getTime() + 60 * 60 * 1000).toISOString(),
    122000, today, false, "میلگرد", "manual-user-provided-carry-forward", false
  );
  assert.match(carryForward.status, /آخرین نرخ ثبت‌شده؛ تمدید بدون تغییر/);
  assert.match(carryForward.price, /۱۲۲|122/);
  assert.match(carryForward.meta, /تاریخ تمدید فهرست/);

  // Carry-forward prices must disappear when their publication date is no longer today.
  const expiredCarryForward = await evaluateFeed(
    oldDay, now.toISOString(), 122000, oldDay, false, "میلگرد",
    "manual-user-provided-carry-forward", false
  );
  assert.equal(expiredCarryForward.status, "نیازمند بررسی");
  assert.equal(expiredCarryForward.price, "استعلام قیمت");

  const staleDate = await evaluateFeed(oldDay, now.toISOString());
  assert.equal(staleDate.status, "نیازمند بررسی");
  assert.match(staleDate.title, /استعلام/);
  assert.match(staleDate.meta, /قیمت‌ها نیازمند بررسی هستند/);

  const staleTimestamp = await evaluateFeed(today, new Date(now.getTime() - 27 * 60 * 60 * 1000).toISOString());
  assert.equal(staleTimestamp.status, "نیازمند بررسی");

  const missingDate = await evaluateFeed("", now.toISOString());
  assert.equal(missingDate.status, "نیازمند بررسی");

  // A row with an older price date must stay hidden even when the feed itself is current.
  const mismatchedRow = await evaluateFeed(today, now.toISOString(), 122000, oldDay);
  assert.equal(mismatchedRow.status, "نیازمند بررسی");
  assert.equal(mismatchedRow.price, "استعلام قیمت");
  const missingPrice = await evaluateFeed(today, now.toISOString(), null);
  assert.equal(missingPrice.status, "نیازمند بررسی");
  assert.equal(missingPrice.price, "استعلام قیمت");

  // A separately verified product family can be displayed while the overall feed remains historical.
  const profileOnly = await evaluateFeed(oldDay, now.toISOString(), 184000, today, true, "پروفیل");
  assert.match(profileOnly.status, /نرخ پایه/);
  assert.match(profileOnly.price, /۱۸۴|184/);
  assert.match(profileOnly.meta, /نرخ برخی گروه‌ها جداگانه تأیید شده/);
  console.log("Price-feed freshness tests passed: verified rates, same-day carry-forward, expired carry-forward, previous-day, stale timestamp, missing publication date, and independently verified product-family rows.");
})().catch(error => { console.error(error); process.exitCode = 1; });
