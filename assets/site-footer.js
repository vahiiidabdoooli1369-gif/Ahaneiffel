(()=>{if(window.__AHANEIFFEL_SITE_FOOTER__)return;window.__AHANEIFFEL_SITE_FOOTER__=true;
const currentPath=window.location.pathname||"/";
if(currentPath.startsWith("/prices/")){
 const notice=document.createElement("aside");
 notice.className="ae-price-status-strip";
 notice.setAttribute("role","note");
 notice.setAttribute("aria-label","وضعیت اعتبار قیمت‌ها");
 notice.textContent="تاریخ اعلام هر نرخ را کنار همان جدول بررسی کنید؛ قیمت قطعی، موجودی و هزینه حمل هنگام سفارش با کارشناس تأیید می‌شود.";
 const style=document.createElement("style");
 style.textContent=".ae-price-status-strip{direction:rtl;box-sizing:border-box;max-width:1200px;margin:14px auto;padding:11px 16px;border:1px solid #e7d7a8;border-right:4px solid #c79a45;border-radius:10px;background:#fffaf0;color:#263b4e;font-family:inherit;font-size:13px;font-weight:600;line-height:2}.ae-price-status-strip+main{margin-top:0}@media(max-width:600px){.ae-price-status-strip{margin:10px 12px;padding:9px 12px;font-size:12px}}";
 document.head.appendChild(style);
 const siteHeader=document.querySelector("header");
 if(siteHeader) siteHeader.insertAdjacentElement("afterend",notice);
 else {const main=document.querySelector("main");if(main)main.insertAdjacentElement("beforebegin",notice);else document.body.prepend(notice);}
}
const footer=document.createElement('footer');footer.className='ae-site-footer';footer.setAttribute('aria-label','پاورقی و پیوندهای اصلی آهن ایفل');
footer.innerHTML=`
<style>
.ae-site-footer{direction:rtl;clear:both;margin-top:48px;background:#081f36;color:#e8f1fa;font-family:inherit;border-top:4px solid #c79a45}
.ae-site-footer *{box-sizing:border-box}.ae-footer-inner{max-width:1200px;margin:auto;padding:38px 18px 20px}
.ae-footer-grid{display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;gap:28px}
.ae-site-footer h2,.ae-site-footer h3{color:#fff;margin:0 0 14px;font-size:17px;line-height:1.8}
.ae-site-footer h2{font-size:23px}.ae-site-footer p{color:#c3d2e0;line-height:2;margin:0 0 12px;font-size:14px}.ae-site-footer .ae-price-disclaimer{margin-top:12px;padding:10px 12px;border-right:3px solid #c79a45;background:#ffffff0d;border-radius:8px;color:#f1dfb8;font-size:13px}
.ae-site-footer ul{list-style:none;margin:0;padding:0}.ae-site-footer li{margin:0 0 9px}
.ae-site-footer a{color:#d7e5f3;text-decoration:none;line-height:1.9;font-size:14px}
.ae-site-footer a:hover,.ae-site-footer a:focus-visible{color:#f3cb78;text-decoration:underline}
.ae-footer-call{display:inline-flex!important;align-items:center;justify-content:center;margin-top:7px;padding:9px 15px;border-radius:9px;background:#c79a45;color:#081f36!important;font-weight:800}
.ae-footer-bottom{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:28px;padding-top:16px;border-top:1px solid #ffffff24;color:#b6c7d7;font-size:12px;line-height:1.9}
.ae-footer-bottom a{font-size:12px}.ae-footer-badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.ae-footer-badges span{font-size:12px;border:1px solid #ffffff2b;border-radius:999px;padding:5px 9px;color:#d4e2ee}
@media(max-width:800px){.ae-footer-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}}
@media(max-width:480px){.ae-footer-inner{padding:30px 16px 18px}.ae-footer-grid{grid-template-columns:1fr;gap:22px}.ae-site-footer h2{font-size:21px}.ae-footer-bottom{display:block}.ae-footer-bottom span{display:block;margin-bottom:5px}}
</style>
<div class="ae-footer-inner"><div class="ae-footer-grid">
<section><h2>آهن ایفل</h2><p>مرجع استعلام و فروش آهن‌آلات ساختمانی و صنعتی در تهران، بازار آهن شادآباد. برای اعلام قیمت نهایی، موجودی، وزن و هزینه حمل با کارشناس فروش تماس بگیرید.</p><p class="ae-price-disclaimer" role="note">نرخ‌های درج‌شده ممکن است مرجع تاریخی یا نیازمند استعلام باشند؛ قیمت و موجودی قطعی فقط پس از تأیید کارشناس فروش اعلام می‌شود.</p><p>نشانی: تهران، بازار آهن شادآباد، بنگاه منشور</p><p>ساعات پاسخ‌گویی: هر روز ۰۸:۳۰ تا ۱۸:۳۰</p><a class="ae-footer-call" href="tel:+989125143831">تماس با کارشناس: ۰۹۱۲۵۱۴۳۸۳۱</a><div class="ae-footer-badges"><span>استعلام قیمت</span><span>بررسی مشخصات فنی</span><span>هماهنگی ارسال</span></div></section>
<nav aria-label="دسته‌بندی محصولات"><h3>محصولات آهن‌آلات</h3><ul>
<li><a href="/products/rebar/">میلگرد</a></li><li><a href="/products/beam/">تیرآهن</a></li><li><a href="/products/profile/">پروفیل و قوطی</a></li><li><a href="/products/angle/">نبشی</a></li><li><a href="/products/channel/">ناودانی</a></li><li><a href="/products/sheet/">ورق سیاه</a></li><li><a href="/products/roofing-sheet/">ورق شیروانی رنگی</a></li><li><a href="/products/perforated-sheet/">ورق پانچ</a></li><li><a href="/products/scaffolding-pipe/">لوله</a></li></ul></nav>
<nav aria-label="قیمت و ابزارها"><h3>قیمت و محاسبات</h3><ul>
<li><a href="/prices/">مرکز قیمت و استعلام آهن‌آلات</a></li><li><a href="/prices/rebar/">قیمت میلگرد</a></li><li><a href="/prices/beam/">قیمت تیرآهن</a></li><li><a href="/prices/profile/">قیمت پروفیل</a></li><li><a href="/prices/angle/">قیمت نبشی</a></li><li><a href="/prices/channel/">قیمت ناودانی</a></li><li><a href="/prices/sheet/">قیمت ورق سیاه</a></li><li><a href="/prices/roofing-sheet/">قیمت ورق شیروانی</a></li><li><a href="/tools/">ابزارهای محاسبه</a></li></ul></nav>
<nav aria-label="راهنما و اطلاعات"><h3>راهنما و ارتباط</h3><ul>
<li><a href="/guides/">راهنمای خرید آهن‌آلات</a></li><li><a href="/about/">درباره آهن ایفل</a></li><li><a href="/contact/">تماس با ما</a></li><li><a href="/buy-iron/">ثبت درخواست خرید</a></li><li><a href="https://rubika.ir/Ahaneiffel" target="_blank" rel="noopener noreferrer">آهن ایفل در روبیکا</a></li><li><a href="https://ble.ir/%D8%A8%D8%A7%D8%B2%D8%A7%D8%B1%DA%AF%D8%A7%D9%86%DB%8C%20%D9%81%D9%84%D8%B2%D8%A7%D8%AA%20%D8%A7%DB%8C%D9%81%D9%84" target="_blank" rel="noopener noreferrer">آهن ایفل در بله</a></li></ul></nav>
</div><div class="ae-footer-bottom"><span>© <span id="ae-footer-year"></span> آهن ایفل | تمامی حقوق محفوظ است.</span><span>قیمت‌ها و موجودی نهایی هنگام ثبت سفارش تأیید می‌شوند.</span><a href="/">بازگشت به صفحه اصلی</a></div></div>`;
const main=document.querySelector('main');if(main&&main.parentNode)main.insertAdjacentElement('afterend',footer);else document.body.appendChild(footer);
const y=footer.querySelector('#ae-footer-year');if(y)y.textContent=String(new Date().getFullYear());

/* Site-wide page date refresh: 2026-12-14 / 1405-09-24 */
(()=> {
 const iso='2026-12-14', fa='۱۴۰۵/۰۹/۲۴';
 let meta=document.querySelector('meta[name="dateModified"]');
 if(!meta){meta=document.createElement('meta');meta.setAttribute('name','dateModified');document.head.appendChild(meta);}
 meta.setAttribute('content',iso);
 const walk=o=>{let found=false;if(Array.isArray(o)){o.forEach(x=>{if(x&&typeof x==='object')found=walk(x)||found;});return found;}
 if(o&&typeof o==='object'){if(Object.prototype.hasOwnProperty.call(o,'dateModified')){o.dateModified=iso;found=true;}
 Object.keys(o).forEach(k=>{if(o[k]&&typeof o[k]==='object')found=walk(o[k])||found;});}return found;};
 let schemaFound=false;
 document.querySelectorAll('script[type="application/ld+json"]').forEach(s=>{try{const data=JSON.parse(s.textContent);if(walk(data)){s.textContent=JSON.stringify(data);schemaFound=true;}}catch(e){}});
 if(!schemaFound){const s=document.createElement('script');s.type='application/ld+json';s.textContent=JSON.stringify({'@context':'https://schema.org','@type':'WebPage','url':document.querySelector('link[rel="canonical"]')?.href||location.href,'dateModified':iso});document.head.appendChild(s);}
 const visible=document.querySelectorAll('.ae-page-review-date,.price-update-date,[data-last-updated]');
 if(visible.length){visible.forEach(el=>{if(el.classList.contains('ae-page-review-date'))el.textContent='آخرین بازبینی محتوای این صفحه: '+fa;
 else {let node=[...el.childNodes].find(n=>n.nodeType===3);if(node)node.textContent=' '+fa+' · ';else el.appendChild(document.createTextNode(' '+fa));}});}
 else {const main=document.querySelector('main');if(main){const p=document.createElement('p');p.className='ae-page-review-date';p.textContent='تاریخ آخرین به‌روزرسانی صفحه: '+fa;p.style.cssText='font-size:13px;color:#62758a;margin:8px 0 16px;text-align:right';main.insertBefore(p,main.firstChild);}}
})();

})();
