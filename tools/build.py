#!/usr/bin/env python3
"""Generate the Cryotap multi-app site.  Run from the repo root:  python3 tools/build.py"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from apps import APPS, CONTACT, DEVELOPER, DRAFT_DATE, SITE_NAME  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = Path(__file__).parent / "content"
esc = html.escape

LEGAL = [
    ("privacy", "Privacy policy"),
    ("data-safety", "Data safety"),
    ("terms", "Terms"),
    ("support", "Support"),
]


def home_file(app):
    return f"{app['name']}.html"


def style_vars(app):
    return f"--accent:{app['accent']};--on-accent:{app['on_accent']}"


def icon_html(app, base, cls="ico"):
    if app.get("icon"):
        sq = " sq" if app.get("square_icon") else ""
        return f'<img class="{cls}{sq}" src="{base}{app["icon"]}" alt="">'
    return f'<span class="{cls} mono" style="--accent:{app["accent"]};--on-accent:{app["on_accent"]}" aria-hidden="true">{esc(app["name"][0])}</span>'


# ---------------------------------------------------------------- navigation
def nav(base, current=None):
    items = []
    for a in APPS:
        is_cur = current is a
        links = [(f"{base}{home_file(a)}", "Overview")] + [
            (f"{base}{a['slug']}/{k}.html", label) for k, label in LEGAL
        ]
        menu = "".join(f'<a href="{h}">{esc(l)}</a>' for h, l in links)
        items.append(
            f'<div class="dd{" cur" if is_cur else ""}">'
            f'<button type="button" class="dd-btn" aria-expanded="false">{icon_html(a, base, "dot")}{esc(a["name"])}'
            f'<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'
            f'<div class="menu" style="{style_vars(a)}"><div class="menu-h">{esc(a["name"])}</div>{menu}</div></div>'
        )
    home_cur = ' aria-current="page"' if current is None and current != "x" else ""
    return (
        '<header class="nav"><div class="nav-in">'
        f'<a class="brand" href="{base}index.html"><span class="logo" aria-hidden="true"></span>{SITE_NAME}</a>'
        '<button type="button" class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>'
        f'<nav id="nav">{"".join(items)}</nav>'
        "</div></header>"
    )


def subbar(app, base, active=None):
    """Current app's own links: replaces the generic Terms/Privacy/Data safety/Support links."""
    links = [("", "Overview", f"{base}{home_file(app)}")] + [
        (k, l, f"{base}{app['slug']}/{k}.html") for k, l in LEGAL
    ]
    out = "".join(
        f'<a href="{h}"{" aria-current=page" if k == active else ""}>{esc(l)}</a>' for k, l, h in links
    )
    return (
        f'<div class="subbar" style="{style_vars(app)}"><div class="subbar-in">'
        f'{icon_html(app, base, "dot")}<strong>{esc(app["name"])}</strong><nav aria-label="{esc(app["name"])} pages">{out}</nav>'
        "</div></div>"
    )


def footer(base, app=None):
    if app:
        links = f'<a href="{base}index.html">All apps</a>' + f'<a href="{base}{home_file(app)}">{esc(app["name"])}</a>' + "".join(
            f'<a href="{base}{app["slug"]}/{k}.html">{esc(l)}</a>' for k, l in LEGAL
        )
        note = f"&copy; 2026 {DEVELOPER}. {esc(app['name'])} is an independent app."
        if app["slug"] == "rusty":
            note = f"&copy; 2026 {DEVELOPER}. Rusty is an independent browser and is not affiliated with Google, Opera, Brave or Mozilla."
        if app["slug"] == "rusting":
            note = f"&copy; 2026 {DEVELOPER}. Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft."
        return f'<footer><div class="foot-in">{links}<span>{note}</span></div></footer>'
    cols = "".join(
        f'<div><h4>{esc(a["name"])}</h4>'
        + "".join(f'<a href="{base}{a["slug"]}/{k}.html">{esc(l)}</a>' for k, l in LEGAL)
        + "</div>"
        for a in APPS
    )
    return (
        f'<footer><div class="foot-in foot-cols">{cols}</div>'
        f'<div class="foot-in"><span class="foot-note">&copy; 2026 {DEVELOPER}. The apps here are independent and not affiliated with Google, Microsoft, Mojang, Opera, Brave or Mozilla.</span></div></footer>'
    )


JS = """<script>
(function(){
var nav=document.querySelector('.nav'),burger=nav.querySelector('.burger');
function closeAll(except){nav.querySelectorAll('.dd.open').forEach(function(d){if(d!==except){d.classList.remove('open');d.querySelector('.dd-btn').setAttribute('aria-expanded','false')}})}
nav.querySelectorAll('.dd-btn').forEach(function(b){b.addEventListener('click',function(e){e.stopPropagation();var d=b.parentNode,o=!d.classList.contains('open');closeAll(d);d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
burger.addEventListener('click',function(e){e.stopPropagation();var o=!nav.classList.contains('show');nav.classList.toggle('show',o);burger.setAttribute('aria-expanded',o)});
document.addEventListener('click',function(){closeAll()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeAll();nav.classList.remove('show');burger.setAttribute('aria-expanded','false')}});
})();
</script>"""


def page(title, desc, body, base="", app=None, active=None, extra_head="", noindex=False):
    style = f' style="{style_vars(app)}"' if app else ""
    sub = subbar(app, base, active) if app else ""
    if app is None and base == "":
        icons = '<link rel="icon" type="image/png" href="/assets/favicon.png">\n<link rel="apple-touch-icon" href="/assets/favicon.png">'
    else:
        icons = f'<link rel="icon" href="{base}assets/favicon.png">\n<link rel="apple-touch-icon" href="{base}assets/icon-192.png">'
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="en"{style}>
<head>
<meta charset="utf-8">
{extra_head}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}{icons}
<link rel="stylesheet" href="{base}assets/style.css">
</head>
<body>
{nav(base, app)}
{sub}<main>
{body}
</main>
{footer(base, app)}
{JS}
</body>
</html>
"""


def write(rel, text):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- hub
def build_hub():
    cards = []
    for a in APPS:
        badge = {
            "available": '<span class="badge ok">Available</span>',
            "warning": '<span class="badge warning">Testing</span>',
        }.get(a["status"], '<span class="badge">In development</span>')
        cta = ""
        if a.get("download"):
            cta = f'<a class="btn sm" href="{a["download"]}">Google Play</a>'
        cards.append(
            f'<article class="app-card" style="{style_vars(a)}">'
            f'<a class="stretch" href="{home_file(a)}" aria-label="{esc(a["name"])}"></a>'
            f'<div class="app-top">{icon_html(a, "", "app-ico")}{badge}</div>'
            f'<h3>{esc(a["name"])}</h3><p class="kind">{esc(a["kind"])} &middot; {esc(a["platforms"])}</p>'
            f'<p>{esc(a["tagline"])}</p>'
            f'<div class="app-links"><a class="btn sm alt" href="{home_file(a)}">Details</a>{cta}'
            f'<a class="plain" href="{a["slug"]}/privacy.html">Privacy</a><a class="plain" href="{a["slug"]}/support.html">Support</a></div>'
            "</article>"
        )
    body = f"""<section class="hero hub">
<p class="eyebrow">{SITE_NAME}</p>
<h1>Small, fast, private apps.</h1>
<p class="lead">Independent apps built in Rust with a native shell. No accounts to make, no data sold. Pick an app to see what it does, or use the menu above for each app's privacy policy, data safety, terms and support.</p>
</section>
<section class="apps" id="apps">
{"".join(cards)}
</section>
<section class="about">
<h2>How the menu works</h2>
<p>Every app has its own menu at the top of the page. Open it for the app's overview, privacy policy, data safety summary, terms of service and support page. While you are reading an app's pages, the bar underneath the menu always shows that app's own versions of those pages.</p>
<p class="sub">Questions about any app: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
</section>"""
    extra = '<meta name="google-site-verification" content="-u3RJO0cTvLkAroqaX3qKR57DUwkk_ikLuxbflkcGHE"/>\n'
    write(
        "index.html",
        page(SITE_NAME, "Cryotap's Apps: small, fast, private apps built in Rust, including the Rusty Android browser and the FerroFiles file manager.", body, "", None, None, extra),
    )


# ---------------------------------------------------------------- Rusty (original text, unchanged)
def build_custom(app):
    slug, n = app["slug"], app["name"]
    home = (CONTENT / slug / "home.html").read_text(encoding="utf-8")
    home = re.sub(r'href="(privacy|terms|data-safety|support)\.html"', rf'href="{slug}/\1.html"', home)
    home = home.replace('href="index.html"', f'href="{home_file(app)}"')
    home_t = {"rusty": "Rusty browser for Android"}.get(slug, f"{n} - {app['kind']}")
    write(home_file(app), page(home_t, app["tagline"], home, "", app, ""))
    meta = {
        "privacy": ("Privacy policy", f"How {n} handles data."),
        "terms": ("Terms of service", f"The terms for using {n}."),
        "data-safety": ("Data safety", f"A plain summary of what {n} does with data."),
        "support": ("Support", f"Help and contact details for {n}."),
    }
    for k, (t, d) in meta.items():
        body = (CONTENT / slug / f"{k}.html").read_text(encoding="utf-8")
        body = body.replace('href="index.html"', f'href="../{home_file(app)}"')
        write(f"{slug}/{k}.html", page(f"{t} - {n}", d, body, "../", app, k))
    if slug == "rusty":
        # old root URLs (already used in store listings) keep working
        for k, _ in LEGAL:
            write(
                f"{k}.html",
                f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting</title>'
                f'<meta http-equiv="refresh" content="0; url=rusty/{k}.html"><link rel="canonical" href="https://cryotap.github.io/rusty/{k}.html">'
                f'<meta name="robots" content="noindex"></head><body><p>This page has moved to <a href="rusty/{k}.html">rusty/{k}.html</a>.</p></body></html>\n',
            )


# ---------------------------------------------------------------- other apps (draft templates)
DRAFT_BANNER = (
    '<div class="callout draft"><strong>Draft.</strong> {name} has not been released yet. This page describes how it is '
    "designed to handle data and will be reviewed and finalised before release.</div>"
)


def perm_list(a):
    return "".join(f"<li><strong>{esc(n)}:</strong> {esc(d)}</li>" for n, d in a["permissions"])


def build_other(a):
    n = esc(a["name"])
    plural = "platforms" if "," in a["platforms"] else "platform"
    # overview
    feats = "".join(f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in a["features"])
    home = f"""<section class="hero">
{icon_html(a, "", "icon")}
<h1>{n}</h1>
<p class="lead">{esc(a["lead"])}</p>
<div class="btns"><span class="btn disabled" aria-disabled="true">Coming soon</span><a class="btn alt" href="{a["slug"]}/privacy.html">Privacy policy</a></div>
<p class="note">{esc(a["kind"])} &middot; {esc(a["platforms"])} &middot; In development</p>
</section>
<section class="grid">{feats}</section>
<section>
<h2>Status</h2>
<p>{n} is still being built and is not available to download yet. Its privacy policy, data safety summary, terms and support page are already here so you can see how it is designed to treat your data.</p>
</section>
<section>
<h2>Questions</h2>
<p>See <a href="{a["slug"]}/support.html">Support</a> for contact details, or read the <a href="{a["slug"]}/privacy.html">privacy policy</a> and <a href="{a["slug"]}/data-safety.html">data safety summary</a>.</p>
</section>"""
    write(home_file(a), page(f"{a['name']} - {a['kind']}", a["tagline"], home, "", a, ""))

    banner = DRAFT_BANNER.format(name=n)
    meta = f'<p class="meta">App: {n} ({esc(a["kind"])}) &middot; Developer: {DEVELOPER} &middot; Last updated: {DRAFT_DATE}</p>'

    privacy = f"""<h1 class="page">Privacy policy</h1>
{meta}
{banner}
<div class="callout"><strong>In short:</strong> {n} has no accounts, no analytics and no ads. {DEVELOPER} does not run a server that receives your data, and does not sell personal information.</div>

<h2>1. Who we are</h2>
<p>{n} is an app published by {DEVELOPER} ("we", "us"). You can contact us at <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>

<h2>2. Information we collect</h2>
<p><strong>We do not collect any personal information ourselves.</strong> {n} does not have user accounts, does not ask for your name, email address or phone number, and does not include analytics, advertising or crash-reporting software.</p>

<h2>3. Information stored on your device</h2>
<p>{n} keeps its settings and the content you create inside it on your device only. Uninstalling the app removes the data stored in its private storage.</p>

<h2>4. Permissions</h2>
<p>{n} asks for these permissions, and only uses them for the reason given:</p>
<ul>{perm_list(a)}</ul>

<h2>5. Sharing and selling</h2>
<p>We do not sell, rent or share personal information, because we do not have any.</p>

<h2>6. Children</h2>
<p>{n} is a general-purpose app for people aged 18 and over and is not directed to children. We do not knowingly collect any information from anyone, including children.</p>

<h2>7. Your rights</h2>
<p>Depending on where you live (for example under the UK GDPR, EU GDPR or California privacy law), you may have rights to access, correct or delete personal data held about you. We do not hold personal data about you. If you have a question, contact us at the address above.</p>

<h2>8. Changes to this policy</h2>
<p>If we change how {n} handles data, we will update this page and the date at the top before the change takes effect.</p>

<h2>9. Contact</h2>
<p>Questions or requests: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>"""

    safety = f"""<h1 class="page">Data safety</h1>
<p class="meta">A plain summary for {n}. Read the full <a href="privacy.html">privacy policy</a> for details. Last updated: {DRAFT_DATE}.</p>
{banner}
<div class="tablewrap"><table>
<tr><th>Question</th><th>Answer</th></tr>
<tr><td>Does {DEVELOPER} collect your data?</td><td>No. {DEVELOPER} runs no server that receives data from the app.</td></tr>
<tr><td>Does {DEVELOPER} sell or share your data?</td><td>No.</td></tr>
<tr><td>Accounts or sign-in?</td><td>None. There is no account to create or delete.</td></tr>
<tr><td>Ads?</td><td>None.</td></tr>
<tr><td>Analytics or crash reporting?</td><td>None.</td></tr>
<tr><td>Where is your data kept?</td><td>Only on your device.</td></tr>
<tr><td>Can you delete your data?</td><td>Yes: clear the app's storage in Android settings, or uninstall the app.</td></tr>
</table></div>

<h2>Permissions</h2>
<ul>{perm_list(a)}</ul>"""

    terms = f"""<h1 class="page">Terms of service</h1>
{meta}
{banner}
<h2>1. Using {n}</h2>
<p>By installing or using {n} you agree to these terms. If you do not agree, please uninstall the app. {n} is for people aged 18 and over.</p>

<h2>2. Your responsibilities</h2>
<ul>
<li>Use {n} lawfully. You are responsible for what you do with the app.</li>
<li>Do not use {n} to harm others, break the law, or attack or disrupt any service.</li>
<li>Keep your device and any passwords or PINs you set up secure.</li>
</ul>

<h2>3. Features are not guarantees</h2>
<p>{n} is provided to help you, but we cannot promise it will always work on every device or in every situation. Do not rely on it where a failure could put you or others at risk.</p>

<h2>4. No warranty</h2>
<p>{n} is provided "as is" and "as available". We do not promise that it will be error-free, uninterrupted or suitable for a particular purpose. Nothing in these terms limits any rights you have under consumer law that cannot be excluded.</p>

<h2>5. Limit of liability</h2>
<p>To the extent the law allows, {DEVELOPER} is not liable for loss of data, loss of access, or any indirect or consequential loss arising from your use of {n}. Nothing here limits liability that cannot lawfully be limited, such as for death or personal injury caused by negligence, or for fraud.</p>

<h2>6. Ownership</h2>
<p>{n} and its design belong to {DEVELOPER}, apart from third-party components that keep their own licences. You keep ownership of your own data.</p>

<h2>7. Changes and ending</h2>
<p>We may update these terms and the app. When we change them we will update the date at the top. You can stop using {n} at any time by uninstalling it.</p>

<h2>8. Contact</h2>
<p>Questions about these terms: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>"""

    faq = "".join(f"<h3>{esc(q)}</h3><p>{esc(ans)}</p>" for q, ans in a["support_faq"])
    support = f"""<h1 class="page">Support</h1>
<p class="meta">Get help with {n}.</p>

<h2>Contact</h2>
<p>Email <a href="mailto:{CONTACT}">{CONTACT}</a> and include your device, its Android version or operating system, and what happened. We aim to reply within a few days.</p>

<h2>Frequently asked questions</h2>
{faq}
<h3>How do I delete my data?</h3>
<p>Clear the app's storage in Android settings, or uninstall the app. {n} has no accounts and keeps no data about you on any server. See the <a href="privacy.html">privacy policy</a>.</p>

<h2>Report a security problem</h2>
<p>Please email <a href="mailto:{CONTACT}">{CONTACT}</a> with the subject "Security" and give us a reasonable chance to fix it before you share details publicly.</p>"""

    pages = {
        "privacy": ("Privacy policy", privacy, f"How {a['name']} handles data."),
        "data-safety": ("Data safety", safety, f"A plain summary of what {a['name']} does with data."),
        "terms": ("Terms of service", terms, f"The terms for using {a['name']}."),
        "support": ("Support", support, f"Help and contact details for {a['name']}."),
    }
    for k, (t, body, d) in pages.items():
        write(f"{a['slug']}/{k}.html", page(f"{t} - {a['name']}", d, body, "../", a, k))


def main():
    build_hub()
    for a in APPS:
        if (CONTENT / a["slug"] / "home.html").exists():
            build_custom(a)
        else:
            build_other(a)
    write("404.html", page("Page not found - " + SITE_NAME, "Page not found.", '<section class="hero"><h1>Page not found</h1><p class="lead">That page does not exist. Try the <a href="/index.html">apps list</a>.</p></section>', "/"))
    print("built", len(APPS), "apps")


if __name__ == "__main__":
    main()
