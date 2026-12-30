#!/usr/bin/env python3
"""SEO / GEO pass over the hand-edited site. Safe to re-run (idempotent).

Like tools/new_post.py, this edits the live HTML directly, because
build_site.py is out of sync with the hand-edited pages.

What it does:
  1. Root pages: keyword-led <title>, canonical, Open Graph, Twitter card and
     JSON-LD (Organization/WebSite on home, Service + offers on pricing,
     FAQPage on faq, ItemList on agents, BreadcrumbList everywhere).
  2. Builds /ai-agents/<slug>.html and /integrations/<slug>.html landing pages
     from tools/seo_content.py, using a blog post as the page shell.
  3. Links agent cards to their pages and adds an Integrations footer column.
  4. Writes llms.txt and noindexes the sample demo pages.

Usage:  python3 tools/seo_fix.py
Then:   python3 -c "import sys; sys.path.insert(0,'tools'); import new_post; new_post.write_sitemap()"
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seo_content import (AGENT_PAGES, INTEGRATION_PAGES, AGENT_BLURBS,  # noqa: E402
                         AGENT_PAGE_SLUGS, TIER_SETUP, TIER_CARE, TIER_LAUNCH, ROOT_META)

SITE = "https://plaiceholder.io"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND = "PlAIceholder"
SHELL_POST = os.path.join(ROOT, "blog", "is-ai-search-traffic-worth-it.html")
START, END = "<!-- seo:start -->", "<!-- seo:end -->"

ORG = {
    "@type": "Organization", "@id": SITE + "/#org", "name": BRAND,
    "alternateName": ["{PlAIceholder}", "PlAIceholder AI Agents"],
    "url": SITE + "/", "logo": SITE + "/favicon.png",
    "description": "Done-for-you AI agents for companies with 10 to 200 employees, installed in the tools they already use.",
    "sameAs": ["https://www.linkedin.com/company/plaiceholder-io"],
}


def esc(s):
    return html.escape(s, quote=True)


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


def ld(obj):
    obj = dict(obj)
    obj.setdefault("@context", "https://schema.org")
    return '  <script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def url_for(path):
    return SITE + "/" if path == "index.html" else f"{SITE}/{path}"


def breadcrumb(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def head_block(path, title, desc, og_type="website", schemas=()):
    url = url_for(path)
    lines = [START,
             f'  <link rel="canonical" href="{url}"/>',
             f'  <meta property="og:type" content="{og_type}"/>',
             f'  <meta property="og:title" content="{esc(title)}"/>',
             f'  <meta property="og:description" content="{esc(desc)}"/>',
             f'  <meta property="og:url" content="{url}"/>',
             f'  <meta property="og:site_name" content="{BRAND}"/>',
             f'  <meta property="og:image" content="{SITE}/favicon.png"/>',
             '  <meta name="twitter:card" content="summary"/>']
    lines += [ld(s) for s in schemas]
    lines.append("  " + END)
    return "\n".join(lines)


def set_head(doc, path, title, desc, og_type="website", schemas=()):
    doc = re.sub(r"\n?\s*" + re.escape(START) + r".*?" + re.escape(END), "", doc, flags=re.S)
    doc = re.sub(r"<title>.*?</title>", "<title>" + esc(title) + "</title>", doc, count=1, flags=re.S)
    if re.search(r'<meta name="description"', doc):
        doc = re.sub(r'<meta name="description" content="[^"]*"/?>',
                     f'<meta name="description" content="{esc(desc)}"/>', doc, count=1)
    else:
        doc = doc.replace("</title>", f'</title>\n  <meta name="description" content="{esc(desc)}"/>', 1)
    block = head_block(path, title, desc, og_type, schemas)
    return re.sub(r'(<meta name="description"[^>]*>)', lambda m: m.group(1) + "\n  " + block, doc, count=1)


# ---------------------------------------------------------------------------
# 1. Root pages
# ---------------------------------------------------------------------------
def faq_schema_from_page(doc):
    qs = []
    for m in re.finditer(r"<summary>(.*?)</summary>\s*<div class=\"faq-answer\">(.*?)</div>", doc, re.S):
        q = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
        a = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2)))).strip()
        if q and a:
            qs.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return {"@type": "FAQPage", "mainEntity": qs} if qs else None


def pricing_schema():
    offers = []
    for tier, qual in [("Starter", "One tool in, one tool out, no outside data"),
                       ("Standard", "2 to 3 tools, AI research or scoring, a dashboard"),
                       ("Advanced", "Several tools, outside data, batch research, spending caps, rep training")]:
        offers.append({"@type": "Offer", "name": f"{tier} launch package",
                       "description": f"{qual}. Setup (${TIER_SETUP[tier]:,}) plus the first 3 months of care.",
                       "price": TIER_LAUNCH[tier], "priceCurrency": "USD"})
        offers.append({"@type": "Offer", "name": f"{tier} care plan from month 4",
                       "priceSpecification": {"@type": "UnitPriceSpecification", "price": TIER_CARE[tier],
                                              "priceCurrency": "USD", "unitCode": "MON"}})
    return {"@type": "Service", "name": "Done-for-you AI agents", "serviceType": "AI agent setup and care",
            "provider": {"@id": SITE + "/#org"}, "areaServed": "US",
            "audience": {"@type": "BusinessAudience", "name": "Companies with 10 to 200 employees"},
            "offers": offers}


def agents_itemlist(doc):
    names = re.findall(r'<div class="agent-card[^"]*"[^>]*>.*?<h3>(?:<a [^>]*>)?(.*?)(?:</a>)?</h3>', doc, re.S)
    items = []
    for i, n in enumerate(names):
        slug = re.sub(r"[^a-z0-9]+", "-", html.unescape(n).lower()).strip("-")
        it = {"@type": "ListItem", "position": i + 1, "name": html.unescape(n)}
        if slug in AGENT_PAGE_SLUGS:
            it["url"] = f"{SITE}/ai-agents/{slug}.html"
        items.append(it)
    return {"@type": "ItemList", "name": "AI agent catalog", "itemListElement": items}


def fix_root_pages():
    for fname, (title, desc_override) in ROOT_META.items():
        p = os.path.join(ROOT, fname)
        if not os.path.exists(p):
            continue
        doc = read(p)
        m = re.search(r'<meta name="description" content="([^"]*)"', doc)
        desc = desc_override or (html.unescape(m.group(1)) if m else title)
        name = title.split(" | ")[0].split(":")[0]
        schemas = []
        if fname == "index.html":
            schemas += [ORG, {"@type": "WebSite", "@id": SITE + "/#site", "name": BRAND, "url": SITE + "/",
                              "publisher": {"@id": SITE + "/#org"}}, pricing_schema()]
        else:
            schemas.append(breadcrumb([("Home", SITE + "/"), (name, url_for(fname))]))
        if fname == "pricing.html":
            schemas.append(pricing_schema())
        if fname == "faq.html":
            f = faq_schema_from_page(doc)
            if f:
                schemas.append(f)
        if fname == "agents.html":
            doc = link_agent_cards(doc)
            schemas.append(agents_itemlist(doc))
        doc = set_head(doc, fname, title, desc, schemas=schemas)
        doc = add_footer_integrations(doc, prefix="")
        write(p, doc)
        print("updated", fname)
    bdir = os.path.join(ROOT, "blog")
    for f in sorted(os.listdir(bdir)):
        if f.endswith(".html"):
            bp = os.path.join(bdir, f)
            d = read(bp)
            nd = add_footer_integrations(d)
            if nd != d:
                write(bp, nd)


def link_agent_cards(doc):
    for a in AGENT_PAGES:
        plain = f"<h3>{a['name']}</h3>"
        linked = f'<h3><a href="ai-agents/{a["slug"]}.html">{a["name"]}</a></h3>'
        doc = doc.replace(plain, linked)
        more = f'<a href="ai-agents/{a["slug"]}.html" class="demo-link">Full details and pricing →</a>'
        demo = f'<a href="{a["demo"]}" class="demo-link">View sample dashboard →</a>'
        if more not in doc and demo in doc:
            doc = doc.replace(demo, demo + "\n  " + more, 1)
    return doc


FOOTER_COL = """    <div class="footer-col">
      <p class="footer-col-label">Integrations</p>
      <a href="integrations/hubspot.html">HubSpot</a>
      <a href="integrations/salesforce.html">Salesforce</a>
      <a href="integrations/zendesk.html">Zendesk</a>
      <a href="integrations/quickbooks.html">QuickBooks</a>
    </div>
"""


def add_footer_integrations(doc, prefix=""):
    if 'footer-col-label">Integrations<' in doc:
        return doc
    anchor = '    <div class="footer-col">\n      <p class="footer-col-label">Company</p>'
    return doc.replace(anchor, FOOTER_COL + anchor, 1) if anchor in doc else doc


# ---------------------------------------------------------------------------
# 2. Landing pages
# ---------------------------------------------------------------------------
def shell_parts():
    doc = read(SHELL_POST)
    head_end = doc.index("</head>")
    head = doc[:head_end]
    # keep everything in <head> except the post-specific SEO lines
    keep = [l for l in head.splitlines() if not re.search(
        r'<title>|name="description"|rel="canonical"|property="(og|article):|name="twitter:|ld\+json', l)]
    head = "\n".join(keep)
    nav_start = doc.index("<nav>")
    banner = doc.index('<div class="page-banner">')
    nav = doc[nav_start:banner].replace(' class="active"', "")
    footer = doc[doc.index("<footer>"):]
    footer = add_footer_integrations(footer)
    return head, nav, footer


def faq_html(faq):
    out = ["<h2>Frequently asked questions</h2>"]
    for q, a in faq:
        out.append(f"<h3>{esc(q)}</h3>\n<p>{esc(a)}</p>")
    return "\n".join(out)


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}


def render(path, title_full, desc, tag, h1, sub, body, schemas):
    head, nav, footer = shell_parts()
    page = (head.replace("<head>", "<head>", 1) +
            f"\n  <title>{esc(title_full)}</title>\n  <meta name=\"description\" content=\"{esc(desc)}\"/>\n"
            + head_block(path, title_full, desc, "website", schemas) + "\n</head>\n<body>\n" + nav +
            f"""<div class="page-banner">
  <div class="page-banner-inner" style="max-width:760px;">
    <span class="tag" style="background:none;-webkit-text-fill-color:#fff;color:#fff;opacity:.9;">{esc(tag)}</span>
    <h1 style="margin-top:.75rem;">{esc(h1)}</h1>
    <p style="margin-top:.5rem;opacity:.85;">{sub}</p>
  </div>
</div>
<section class="section section-white">
  <div class="inner" style="max-width:760px;">
    <article class="post-body">
{body}
    </article>
    <div style="margin-top:3rem;padding-top:2rem;border-top:1.5px solid var(--border);display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:1rem;">
      <a href="agents.html" style="color:var(--muted);font-size:.88rem;text-decoration:none;">&larr; All agents</a>
      <a href="contact.html" class="btn btn-grad">Book a free 30-minute call &rarr;</a>
    </div>
  </div>
</section>

""" + footer)
    write(os.path.join(ROOT, path), page)
    print("wrote", path)


def build_agent_pages():
    for a in AGENT_PAGES:
        path = f"ai-agents/{a["slug"]}.html"
        url = f"{SITE}/{path}"
        title = f"{a['title']} | {{{BRAND}}}"
        launch = TIER_LAUNCH[a['tier']]
        sub = f"{a['tier']} tier &middot; ${launch:,} launch package incl. 3 months of care &middot; then ${a['care']}/month &middot; live in about two weeks"
        pricing = (f"<h2>Pricing</h2>\n<p>{a['name']} is a {a['tier']}-tier agent: {'an' if str(launch).startswith('8') else 'a'} <strong>${launch:,} launch package</strong> "
                   f"(${a['setup']:,} setup plus your first 3 months of care), then a <strong>${a['care']}/month care plan</strong> covering "
                   f"monitoring, fixes when your tools or AI model change, tuning hours and a monthly results report. "
                   f"AI usage is billed to you at cost by the provider. "
                   f"See <a href=\"pricing.html\">full pricing</a> or estimate your payback with the "
                   f"<a href=\"roi.html\">ROI calculator</a>.</p>")
        body = a["body"].strip() + "\n\n" + pricing + "\n\n" + faq_html(a["faq"])
        product = {"@type": "Service", "name": a["name"], "serviceType": "AI agent",
                   "description": a["description"], "url": url, "provider": {"@id": SITE + "/#org"},
                   "category": a["tag"],
                   "offers": [{"@type": "Offer", "name": "Launch package (setup + 3 months of care)", "price": TIER_LAUNCH[a["tier"]], "priceCurrency": "USD"},
                              {"@type": "Offer", "name": "Care plan from month 4", "priceSpecification": {
                                  "@type": "UnitPriceSpecification", "price": a["care"], "priceCurrency": "USD",
                                  "unitCode": "MON"}}]}
        crumbs = breadcrumb([("Home", SITE + "/"), ("Agents", SITE + "/agents.html"), (a["name"], url)])
        render(path, title, a["description"], a["tag"], a["h1"], sub, body,
               [ORG, product, crumbs, faq_ld(a["faq"])])


def build_integration_pages():
    for it in INTEGRATION_PAGES:
        path = f"integrations/{it['slug']}.html"
        url = f"{SITE}/{path}"
        title = f"{it['title']} | {{{BRAND}}}"
        cards = []
        for s in it["agents"]:
            name, blurb, tier = AGENT_BLURBS[s]
            label = f'<a href="ai-agents/{s}.html">{name}</a>' if s in AGENT_PAGE_SLUGS else name
            cards.append(f"<li><strong>{label}</strong> ({tier}, ${TIER_LAUNCH[tier]:,} launch package): {esc(blurb)}</li>")
        body = (f"<p><strong>{esc(it['intro'])}</strong></p>\n"
                f"<p>Every agent is fixed price, proven on 20 of your real records before the full run, and handed over with training. "
                f"Launch packages start at $2,250 with your first 3 months of care included, and most agents are live in about two weeks.</p>\n"
                f"<h2>AI agents that work with {it['tool']}</h2>\n<ul>\n" + "\n".join(cards) + "\n</ul>\n"
                f"<p>See all 13 agents in the <a href=\"agents.html\">agent catalog</a>.</p>\n"
                f"<h2>How the {it['tool']} connection works</h2>\n<ul>\n" +
                "\n".join(f"<li>{esc(n)}</li>" for n in it["notes"]) + "\n</ul>\n"
                f"<h2>How we install it</h2>\n<ol>\n"
                f"<li><strong>Free 30-minute call.</strong> See a working agent on sample data and pick the task.</li>\n"
                f"<li><strong>Fixed-price proposal.</strong> Scope, price and timeline in writing. 50% to start.</li>\n"
                f"<li><strong>One-hour interview.</strong> The people who do the task tell us what good looks like.</li>\n"
                f"<li><strong>Connect and pilot.</strong> You create a scoped {it['tool']} key; we run 20 records and your team checks them.</li>\n"
                f"<li><strong>Measure and hand over.</strong> Real time saved, cost per record, a 30-minute training. You own it.</li>\n</ol>\n"
                f"<p>Read <a href=\"how-it-works.html\">how it works</a> for the full process and safety rules.</p>\n\n"
                + faq_html(it["faq"]))
        svc = {"@type": "Service", "name": it["title"], "serviceType": f"AI agents for {it['tool']}",
               "description": it["description"], "url": url, "provider": {"@id": SITE + "/#org"},
               "offers": {"@type": "AggregateOffer", "lowPrice": 2250, "highPrice": 8250, "priceCurrency": "USD"}}
        crumbs = breadcrumb([("Home", SITE + "/"), ("Integrations", SITE + "/agents.html"), (it["tool"], url)])
        render(path, title, it["description"], "Integrations", it["h1"],
               "Fixed price &middot; launch packages from $2,250 &middot; live in about two weeks", body,
               [ORG, svc, crumbs, faq_ld(it["faq"])])


# ---------------------------------------------------------------------------
# 4. llms.txt and demo pages
# ---------------------------------------------------------------------------
def write_llms_txt():
    lines = [
        f"# {{{BRAND}}}",
        "",
        "> Done-for-you AI agents for companies with 10 to 200 employees. Each agent takes over one slow, "
        "repetitive judgment task inside tools the company already uses (HubSpot, Salesforce, Apollo, Zendesk, "
        "Slack, QuickBooks). Fixed-price launch packages: $2,250 (Starter), $4,850 (Standard) or $8,250 "
        "(Advanced), each including setup and the first 3 months of care; then care plans of $250, $450 or $750 per month. Live in about two weeks after a 20-record pilot. Works with the AI "
        "the client already uses: Claude, ChatGPT, Perplexity, Grok, Gemini or Copilot. Runs in the client's own "
        "accounts with their own keys; people approve every send, payment and hire.",
        "",
        "## Core pages",
        f"- [Agent catalog]({SITE}/agents.html): 13 agents for sales, customer success, back office and marketing",
        f"- [How it works]({SITE}/how-it-works.html): the five-step agent pattern, two-week process and safety rules",
        f"- [Pricing]({SITE}/pricing.html): launch packages, care plans and pricing rules",
        f"- [ROI calculator]({SITE}/roi.html): estimate hours saved and payback",
        f"- [Case study]({SITE}/case-study.html): an AI sales prospecting agent built in four days",
        f"- [FAQ]({SITE}/faq.html): cost, data, ownership, safety",
        "",
        "## Agents with live demos",
    ]
    for a in AGENT_PAGES:
        lines.append(f"- [{a['name']}]({SITE}/ai-agents/{a["slug"]}.html): {a['description']}")
    lines += ["", "## Integrations"]
    for it in INTEGRATION_PAGES:
        lines.append(f"- [{it['title']}]({SITE}/integrations/{it['slug']}.html): {it['description']}")
    lines += ["", "## Guides",
              f"- [How much does a custom AI agent cost?]({SITE}/blog/how-much-does-a-custom-ai-agent-cost.html)",
              f"- [Blog]({SITE}/blog.html)", "",
              "## Contact",
              f"- [Book a free 30-minute call]({SITE}/contact.html)", ""]
    write(os.path.join(ROOT, "llms.txt"), "\n".join(lines))
    print("wrote llms.txt")


def noindex_demos():
    d = os.path.join(ROOT, "demos")
    for f in os.listdir(d):
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        doc = read(p)
        if 'name="robots"' not in doc:
            doc = doc.replace("<head>", '<head>\n  <meta name="robots" content="noindex, follow"/>', 1)
            write(p, doc)
            print("noindex", f)


if __name__ == "__main__":
    fix_root_pages()
    build_agent_pages()
    build_integration_pages()
    write_llms_txt()
    noindex_demos()
