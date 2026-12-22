#!/usr/bin/env python3
"""Generates the static pages from one shared shell so header/footer stay identical.
Run: python3 build.py   (outputs *.html next to this file)"""
from pathlib import Path

ROOT = Path(__file__).parent
YEAR = "2026"

NAV = [("index.html", "Home"), ("vaultcode.html", "VaultCode"), ("studio.html", "Studio"), ("contact.html", "Contact")]

def shell(title, desc, body, current, canonical):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>' for href, label in NAV
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://razaspire.com/{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://razaspire.com/{canonical}">
<meta property="og:image" content="https://razaspire.com/assets/razaspire-mark.png">
<meta name="theme-color" content="#0b7a5c">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Razaspire home"><img src="assets/razaspire-wordmark.png" alt="Razaspire"></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav class="nav" id="nav">{nav}</nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div>
      <img src="assets/razaspire-wordmark.png" alt="Razaspire">
      <p>An independent software studio. Privacy-first apps for iPhone and the web.</p>
    </div>
    <div>
      <ul>
        <li><a href="vaultcode.html">VaultCode</a></li>
        <li><a href="studio.html">Studio</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </div>
    <div>
      <ul>
        <li><a href="mailto:support@razaspire.com">support@razaspire.com</a></li>
        <li><a href="https://github.com/razaspire" rel="noopener">GitHub</a></li>
        <li><a href="privacy.html">Privacy</a></li>
      </ul>
    </div>
    <div class="legal">© {YEAR} Razaspire. Apple, iPhone, Face ID and App Store are trademarks of Apple Inc.</div>
  </div>
</footer>
<script>
(function () {{
  var b = document.querySelector('.nav-toggle'), n = document.getElementById('nav');
  if (!b) return;
  b.addEventListener('click', function () {{
    var open = n.classList.toggle('open');
    b.setAttribute('aria-expanded', open ? 'true' : 'false');
    b.textContent = open ? 'Close' : 'Menu';
  }});
}})();
</script>
</body>
</html>
"""

# The "ascent" mark: the R's chevron, repeated and climbing. One bold element for the hero.
ASCENT_SVG = """<svg viewBox="0 0 420 420" role="img" aria-label="Three chevrons climbing upward, Razaspire's mark" xmlns="http://www.w3.org/2000/svg">
  <g fill="none" stroke="#0b7a5c" stroke-width="16" stroke-linejoin="round" stroke-linecap="round">
    <path d="M20 400 L140 280 L260 400" opacity="0.35"/>
    <path d="M100 300 L220 180 L340 300" opacity="0.65"/>
    <path d="M180 200 L300 80 L420 200"/>
  </g>
  <circle cx="300" cy="80" r="14" fill="#35d39a"/>
</svg>"""

HOME = f"""
<section class="hero">
  <div class="wrap">
    <div>
      <h1>Small software,<br>built to be trusted.</h1>
      <p class="lede">Razaspire is an independent studio making privacy-first apps for iPhone and the web. Our first release, VaultCode, keeps your two-factor codes on your device and nowhere else.</p>
      <p class="lede">Founded in 2026. Based in Pakistan, shipping worldwide.</p>
      <div class="hero-actions">
        <a class="btn primary" href="vaultcode.html">See VaultCode</a>
        <a class="btn" href="studio.html">About the studio</a>
      </div>
    </div>
    <div class="ascent">{ASCENT_SVG}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What we make</h2>
      <p>Each product does one job well, works without an account where it can, and keeps your data on your device or in your own hands. This is the current list; it grows slowly on purpose.</p>
    </div>
    <table class="ledger">
      <thead><tr><th>Product</th><th>Platform</th><th>What it does</th><th>Status</th></tr></thead>
      <tbody>
        <tr>
          <td><span class="name"><img src="assets/vaultcode-icon.png" alt=""><a href="vaultcode.html">VaultCode</a></span></td>
          <td>iPhone</td>
          <td class="desc">Two-factor authentication codes generated offline, locked with Face ID, with encrypted backups and a Home Screen widget.</td>
          <td><span class="status building">In development, App Store 2027</span></td>
        </tr>
        <tr>
          <td><span class="name">Document signing</span></td>
          <td>iPhone</td>
          <td class="desc">Sign and fill PDFs on your phone with a finger or Apple Pencil, then share them. No subscription to a desktop suite required.</td>
          <td><span class="status next">Planned</span></td>
        </tr>
        <tr>
          <td><span class="name">Launch waitlists</span></td>
          <td>Web</td>
          <td class="desc">A hosted waitlist with referral links, analytics and email for teams preparing a launch.</td>
          <td><span class="status next">Planned</span></td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>How we build</h2>
      <p>A few rules we hold ourselves to across every product. They cost us some growth tricks; they earn the trust the apps depend on.</p>
    </div>
    <ul class="rule-list">
      <li><h3>No account unless the product needs one</h3><p>An authenticator has no reason to know who you are. Where sign-in is unavoidable, it asks for the minimum and explains why.</p></li>
      <li><h3>Paid for by the people who use it</h3><p>Our apps are free to try and paid to keep. There are no ads, no data brokers and no third-party trackers in anything we ship.</p></li>
      <li><h3>Your data leaves with you</h3><p>Every product has a plain export. Backups are encrypted with keys only you hold, so losing a phone is a nuisance, not a lockout.</p></li>
      <li><h3>Support from the people who wrote the code</h3><p>Questions go to a mailbox read by the team, not a ticket queue. Most get an answer within two working days.</p></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap contact-strip">
    <div>
      <h2>Talk to us</h2>
      <p>Support, press, partnerships or a problem with an app: one address reaches the people who can help.</p>
    </div>
    <a class="email" href="mailto:support@razaspire.com">support@razaspire.com</a>
  </div>
</section>
"""

VAULTCODE = """
<section class="product-hero">
  <div class="wrap">
    <img src="assets/vaultcode-icon.png" alt="VaultCode app icon">
    <div>
      <h1>VaultCode: two-factor codes that stay on your iPhone</h1>
      <p class="lede">An authenticator for every account that offers two-factor sign-in. Codes are generated on your device, locked behind Face ID, and backed up only in files you encrypt yourself.</p>
      <p class="meta">For iPhone. App Store release planned for 2027.</p>
      <div class="hero-actions">
        <a class="btn primary" href="mailto:support@razaspire.com?subject=VaultCode%20launch">Tell me when it launches</a>
        <a class="btn" href="https://vaultcode.razaspire.com/">Support site</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What it does</h2>
      <p>The job is narrow and VaultCode stays inside it: generate the right six digits at the right second, and never lose them.</p>
    </div>
    <div class="feature-grid">
      <div><h3>Scan or type to add an account</h3><p>Point the camera at the QR code a website shows, pick it from a screenshot, or type the setup key. Works with Google, Microsoft, Amazon, GitHub, banks and every service that uses standard TOTP or HOTP codes.</p></div>
      <div><h3>Move in from another app</h3><p>Import from Google Authenticator in one scan using its export feature, or bring a 2FAS or Aegis backup file.</p></div>
      <div><h3>Locked with Face ID</h3><p>The app locks whenever you leave it and unlocks with Face ID, Touch ID or your passcode. Codes are stored in the iOS Keychain, not in files.</p></div>
      <div><h3>Encrypted backups you control</h3><p>Export an AES-256 encrypted backup protected by a passphrase only you know. Restore on a new phone in minutes. We never see it.</p></div>
      <div><h3>Home Screen widget</h3><p>Your most-used codes one glance away, refreshing every thirty seconds without opening the app.</p></div>
      <div><h3>Nothing phones home</h3><p>No account, no servers, no analytics. The only network request the app makes is to Apple's App Store for purchases.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Pricing</h2>
      <p>Free for up to ten accounts. VaultCode Premium removes the limit and adds encrypted backups and widgets. Prices are set in the App Store and shown in the app before you buy.</p>
    </div>
    <p>Questions about the app, or a site that won't scan? The <a href="https://vaultcode.razaspire.com/">support site</a> has answers, and <a href="mailto:support@razaspire.com">support@razaspire.com</a> reaches us directly. Read the <a href="https://vaultcode.razaspire.com/privacy.html">privacy policy</a> and <a href="https://vaultcode.razaspire.com/terms.html">terms of use</a>.</p>
  </div>
</section>
"""

STUDIO = """
<section class="section">
  <div class="wrap">
    <p class="statement">We make the small tools people rely on every day, and we try to deserve that reliance.</p>
  </div>
</section>

<section class="section">
  <div class="wrap cols">
    <div>
      <h3>Who we are</h3>
      <p>Razaspire was founded in 2026 by Ahmad, a software developer based in Pakistan. It is a small studio by design: products are built by the people who answer the support mail, and every release is one we would install on our own phones.</p>
    </div>
    <div>
      <h3>What we work on</h3>
      <p>Utilities for iPhone first, where a focused, well-made app can replace something people tolerate. Then web products for small teams. The first release is VaultCode, a two-factor authenticator; document signing and a launch-waitlist tool are next.</p>
    </div>
    <div>
      <h3>How we decide what to build</h3>
      <p>We look for tools people already pay for but don't love: a clear job, proven demand, and room to be more private, more honest about pricing, or simply better made. Then we build the smallest version that does the whole job.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>What you can expect from any Razaspire app</h2>
      <p>These hold across products and are written into each app's terms.</p>
    </div>
    <ul class="rule-list">
      <li><h3>Honest pricing</h3><p>Free tiers that are useful, paid tiers that are clearly described, and no weekly subscriptions designed to be forgotten.</p></li>
      <li><h3>Local by default</h3><p>Data stays on your device unless a feature can only work otherwise, and then we say so plainly.</p></li>
      <li><h3>A way out</h3><p>Export in a standard format is a feature in every product, not a concession.</p></li>
      <li><h3>Long-term maintenance</h3><p>Apps are kept working with each iOS release. If we ever retire one, you get notice and your data first.</p></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap contact-strip">
    <div>
      <h2>Working with us</h2>
      <p>We're open to partnerships, press and acquisition conversations about individual products. Write to us and a founder replies.</p>
    </div>
    <a class="email" href="mailto:support@razaspire.com">support@razaspire.com</a>
  </div>
</section>
"""

CONTACT = """
<section class="section">
  <div class="wrap contact-strip">
    <div>
      <h2>Contact</h2>
      <p>One address for everything: support for an app, a press question, a partnership idea or a security report. We read every message and usually reply within two working days.</p>
    </div>
    <a class="email" href="mailto:support@razaspire.com">support@razaspire.com</a>
  </div>
</section>
<section class="section">
  <div class="wrap cols">
    <div><h3>App support</h3><p>Start with the <a href="https://vaultcode.razaspire.com/">VaultCode support site</a>, which covers moving to a new phone, importing from other apps and cancelling a subscription. If that doesn't solve it, email us with your iPhone model and iOS version.</p></div>
    <div><h3>Security</h3><p>If you believe you've found a vulnerability in one of our apps, email the address above with "Security" in the subject. We acknowledge reports within two working days and credit researchers who want it.</p></div>
    <div><h3>Press and partnerships</h3><p>Logo files are on request. We're happy to talk about distribution, bundling or acquiring a product; please include what you have in mind in the first message.</p></div>
  </div>
</section>
"""

PRIVACY = """
<section class="prose">
  <div class="wrap">
    <h1>Privacy</h1>
    <p class="meta">This page covers razaspire.com. Each app has its own policy, linked from the app and from its product page.</p>
    <h2>This website</h2>
    <p>razaspire.com is a static site. It sets no cookies, runs no analytics and uses no advertising or tracking scripts. Our hosting provider keeps standard server logs (IP address, pages requested, time) for security and capacity purposes for a limited period. Fonts are loaded from Google Fonts, which receives your browser's request for the font files.</p>
    <h2>Email</h2>
    <p>If you write to support@razaspire.com we keep the correspondence so we can help you and recognise repeat issues. We don't add you to any list and we don't share your address.</p>
    <h2>Our apps</h2>
    <p>Each app's privacy policy describes exactly what it does and doesn't collect. VaultCode's is at <a href="https://vaultcode.razaspire.com/privacy.html">vaultcode.razaspire.com/privacy.html</a>.</p>
    <h2>Contact</h2>
    <p>Questions about privacy: <a href="mailto:support@razaspire.com">support@razaspire.com</a>.</p>
  </div>
</section>
"""

NOTFOUND = """
<section class="prose">
  <div class="wrap">
    <h1>That page isn't here</h1>
    <p class="meta">The address may be out of date, or the page may have moved.</p>
    <p><a class="btn" href="index.html">Go to the homepage</a></p>
  </div>
</section>
"""

PAGES = [
    ("index.html", "Razaspire: privacy-first apps for iPhone and the web", "Razaspire is an independent software studio. Our first release, VaultCode, keeps your two-factor codes on your device.", HOME, "index.html", ""),
    ("vaultcode.html", "VaultCode by Razaspire: two-factor codes that stay on your iPhone", "VaultCode is an offline two-factor authenticator for iPhone with Face ID lock, encrypted backups and a Home Screen widget.", VAULTCODE, "vaultcode.html", "vaultcode.html"),
    ("studio.html", "The studio: who Razaspire is and how we build", "Razaspire is a small, independent studio founded in 2026, building privacy-first utilities for iPhone and web products for small teams.", STUDIO, "studio.html", "studio.html"),
    ("contact.html", "Contact Razaspire", "Support, press, partnerships and security reports: support@razaspire.com.", CONTACT, "contact.html", "contact.html"),
    ("privacy.html", "Privacy at Razaspire", "razaspire.com sets no cookies and runs no analytics. Each app has its own privacy policy.", PRIVACY, None, "privacy.html"),
    ("404.html", "Page not found: Razaspire", "That page isn't here.", NOTFOUND, None, "404.html"),
]

for filename, title, desc, body, current, canonical in PAGES:
    (ROOT / filename).write_text(shell(title, desc, body, current, canonical), encoding="utf-8")
    print("wrote", filename)
