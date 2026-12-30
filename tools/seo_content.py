"""Content for the landing pages built by tools/seo_fix.py.

Facts, prices and agent details come from docs/business-summary-for-website1.md
(the content brief). Keep them in sync with that file and with pricing.html.
Setup prices are shown as "setup + care" so they match the pricing page.
"""

# ---------------------------------------------------------------------------
# Agent pages  ->  /agents/<slug>.html
# ---------------------------------------------------------------------------
AGENT_PAGES = [
    {
        "slug": "invoice-checker",
        "name": "Invoice Checker",
        "tag": "Back office",
        "title": "AI Invoice Matching Agent for QuickBooks",
        "h1": "AI invoice matching agent: check every invoice against its PO before you pay",
        "description": "An AI agent that matches vendor invoices to purchase orders in QuickBooks or CSV exports, flags duplicates and overbilling, and never changes your books. $4,850 launch package.",
        "tier": "Standard", "setup": 3500, "care": 450,
        "demo": "demos/invoice-checker-dashboard.html",
        "keywords": "AI invoice matching, match invoices to purchase orders, accounts payable automation small business, QuickBooks invoice automation",
        "body": """
<p><strong>Invoice Checker is an AI agent that matches every vendor invoice to its purchase order before the payment run.</strong> It flags duplicates, price and quantity overruns, items that aren't on the PO, missing POs and unapproved vendors, and shows the dollars at risk on each one. It works with QuickBooks Online or a CSV export from any accounting system. It is read-only, so it never changes your books.</p>
<p>It is a Standard-tier agent: <strong>$4,850 launch package</strong> ($3,500 setup plus your first 3 months of care), then $450 a month. Live in about two weeks after a 20-invoice pilot.</p>

<h2>What problem does it solve?</h2>
<p>In most companies with 10 to 200 employees, someone in finance checks invoices by hand, or doesn't check them at all. Duplicate invoices, a unit price that crept up, or a bill with no PO behind it slip through because nobody has time to compare every line. Invoice Checker does that comparison on every invoice, every time, and hands your AP team a short list of the ones worth a second look.</p>

<h2>How the invoice matching works</h2>
<ol>
<li><strong>Pull.</strong> It reads open bills, purchase orders and your vendor list from QuickBooks Online or CSV exports.</li>
<li><strong>Check with rules first.</strong> Hard rules find every exception: same vendor and amount twice, price or quantity above the PO, lines not on the PO, no PO at all, vendors not on your approved list.</li>
<li><strong>AI for the fuzzy cases only.</strong> AI reviews things rules can't settle, like a vendor name written two different ways or a line description that doesn't quite match. It can raise a flag, but it can't clear one.</li>
<li><strong>Write back.</strong> You get an exceptions report sorted into <em>Hold payment</em>, <em>Needs a look</em> and <em>Likely fine, confirm</em>, plus a Slack summary before each payment run.</li>
<li><strong>A person decides.</strong> Your team approves or holds each payment. The agent never pays, edits or deletes anything.</li>
</ol>

<h2>What your team sees</h2>
<ul>
<li>An AP dashboard with every flagged invoice, the reason, and the dollars at risk</li>
<li>A pre-payment-run Slack message with the total on hold</li>
<li>A log of every run, so you can show an auditor what was checked and when</li>
</ul>
<p>See a <a href="demos/invoice-checker-dashboard.html">sample Invoice Checker dashboard</a> (fictional data).</p>

<h2>Who it's for</h2>
<p>Controllers, AP managers and owners at companies that process enough vendor invoices that nobody checks every line, typically 50 to a few thousand a month. If you use purchase orders at all, even loosely, it will find something worth knowing.</p>

<h2>Safety rules</h2>
<ul>
<li>Read-only access to your accounting system</li>
<li>Rules find every exception; AI can never clear a flag</li>
<li>Proven on 20 real invoices before the full run</li>
<li>Runs in your accounts with your keys; you own it</li>
</ul>
""",
        "faq": [
            ("Does the Invoice Checker work with QuickBooks?", "Yes. It connects to QuickBooks Online directly, or works from CSV exports of bills and purchase orders from any accounting system."),
            ("Can the AI pay or approve invoices?", "No. It is read-only. It flags invoices for your team, and a person decides whether to pay or hold each one."),
            ("What does AI invoice matching cost?", "Invoice Checker is a Standard-tier agent: a $4,850 launch package including 3 months of care, then $450 a month. AI usage is billed to you at cost by the provider, usually a few cents per invoice."),
            ("What does it flag?", "Duplicate invoices, price or quantity above the PO, items not on the PO, invoices with no PO, and vendors that aren't on your approved list, each with the dollars at risk."),
        ],
    },
    {
        "slug": "renewal-risk-radar",
        "name": "Renewal Risk Radar",
        "tag": "Customer success",
        "title": "Renewal Risk AI Agent: Flag At-Risk Accounts Early",
        "h1": "Renewal risk AI agent: know which customers might not renew, and why",
        "description": "An AI agent that reads tickets, notes and usage for every upcoming renewal, scores churn risk with evidence and alerts your CS team in Slack. $4,850 launch package.",
        "tier": "Standard", "setup": 3500, "care": 450,
        "demo": "demos/renewal-risk-dashboard.html",
        "keywords": "renewal risk AI, customer churn prediction AI, churn risk agent, customer success automation",
        "body": """
<p><strong>Renewal Risk Radar is an AI agent that reads support tickets, account notes and product usage for every customer renewing soon, and flags the ones at risk.</strong> Each flag comes with a risk score, the reasons, links to the evidence and a suggested next step. It works with HubSpot or Salesforce, Zendesk or CRM tickets, Slack and usage exports.</p>
<p>It is a Standard-tier agent: <strong>$4,850 launch package</strong> ($3,500 setup plus your first 3 months of care), then $450 a month. Live in about two weeks after a 20-account pilot.</p>

<h2>What problem does it solve?</h2>
<p>Small customer success teams usually find out an account is at risk on the renewal call, when it's too late. The warning signs were there, spread across tickets, notes and usage data, but nobody had time to read all of it for every account. Renewal Risk Radar reads it for you and puts the accounts that need attention at the top of the list, weeks before the renewal date.</p>

<h2>How churn risk scoring works</h2>
<ol>
<li><strong>Pull.</strong> It gathers renewals coming up, open and recent tickets, account notes and usage figures.</li>
<li><strong>Hard rules first.</strong> Facts like an open urgent ticket, a usage drop or no contact in 60 days add risk that the AI can't override.</li>
<li><strong>AI reads the context.</strong> It reads ticket threads and notes the way a CSM would and explains what it sees, for example repeated complaints about one feature.</li>
<li><strong>Evidence or it's thrown out.</strong> Every reason must cite a real ticket, note or usage number. Reasons without evidence are discarded automatically.</li>
<li><strong>Write back and alert.</strong> Scores and reasons go into your CRM, a CS dashboard shows dollars at risk, and high-risk renewals trigger a Slack alert.</li>
</ol>

<h2>What your team sees</h2>
<ul>
<li>A risk level and score on every renewing account, with reasons and links</li>
<li>A dashboard of renewals at risk, sorted by dollars</li>
<li>Slack alerts for high-risk accounts, with a suggested next step</li>
</ul>
<p>See a <a href="demos/renewal-risk-dashboard.html">sample Renewal Risk Radar dashboard</a> (fictional data).</p>

<h2>Who it's for</h2>
<p>B2B companies with recurring revenue and a customer success team of one to ten people, where each CSM covers more accounts than they can review by hand every month.</p>

<h2>Safety rules</h2>
<ul>
<li>Every reason cites a real ticket, note or usage figure</li>
<li>The agent only writes to its own CRM fields and backs up before any change</li>
<li>It never emails customers; your team decides the next step</li>
</ul>
""",
        "faq": [
            ("How does an AI agent predict churn?", "It combines hard rules, such as open urgent tickets, usage drops and no recent contact, with an AI reading of tickets and notes. Every reason it gives links to the evidence."),
            ("Which tools does Renewal Risk Radar connect to?", "HubSpot or Salesforce for accounts and notes; Zendesk, HubSpot or Salesforce for tickets; Slack for alerts; and product usage exports."),
            ("What does it cost?", "It is a Standard-tier agent: a $4,850 launch package including 3 months of care, then $450 a month. AI usage is billed at cost by the provider."),
            ("Do we need a data team?", "No. You need an admin who can create access keys and an hour with the people who manage renewals today."),
        ],
    },
    {
        "slug": "signal-prospector",
        "name": "Signal Prospector",
        "tag": "Sales",
        "title": "AI Sales Prospecting Agent for HubSpot & Salesforce",
        "h1": "AI sales prospecting agent: find companies with a reason to buy now",
        "description": "An AI agent that finds companies showing buying signals in the news, explains why now, finds verified contacts and saves it all to HubSpot or Salesforce. $8,250 launch package.",
        "tier": "Advanced", "setup": 6000, "care": 750,
        "demo": "demos/signal-prospector-dashboard.html",
        "keywords": "AI sales prospecting agent, buying signal prospecting, AI automation for HubSpot, Salesforce AI automation",
        "body": """
<p><strong>Signal Prospector is an AI agent that finds companies showing buying signals in the news, such as funding, acquisitions, new leaders, expansion or regulatory pressure.</strong> It explains why each company might buy now, finds the right people to contact and saves everything to HubSpot or Salesforce with a score, a tier and source links.</p>
<p>It is an Advanced-tier agent: <strong>$8,250 launch package</strong> ($6,000 setup plus your first 3 months of care), then $750 a month. It was our first build: see the <a href="case-study.html">case study</a>.</p>

<h2>What problem does it solve?</h2>
<p>Reps spend hours reading news and LinkedIn to decide who to call, or they call down a static list with no reason to reach out today. Signal Prospector does the research on every target account and gives each rep a short list of companies with a real, recent reason to talk, plus who to talk to.</p>

<h2>How it works</h2>
<ol>
<li><strong>Pull.</strong> It takes your target companies from Apollo or your CRM.</li>
<li><strong>Research.</strong> AI web search reads recent news for every company, using batch processing to keep AI costs down.</li>
<li><strong>Check.</strong> Any signal without an article the AI really found is thrown out. Scoring rules you can edit turn signals into a Hot, Warm or Cold tier.</li>
<li><strong>Find contacts.</strong> It finds verified contacts for the right roles, within a credit cap you set.</li>
<li><strong>Write back.</strong> Companies, scores, reasons, sources and contacts go into your CRM, and a rep dashboard shows who to call this week with a talk track for each signal.</li>
</ol>

<h2>What your team sees</h2>
<ul>
<li>A score, tier and plain-language reason on every company, with source links</li>
<li>Verified contacts written to the CRM</li>
<li>A weekly "who to call" dashboard with a talk track per signal</li>
</ul>
<p>See a <a href="demos/signal-prospector-dashboard.html">sample Signal Prospector dashboard</a> (fictional data).</p>

<h2>Who it's for</h2>
<p>B2B sales teams of 2 to 20 reps who sell to companies going through change: new funding, a new leader, expansion, an acquisition or new regulation.</p>

<h2>Safety rules</h2>
<ul>
<li>Every signal links to an article the AI actually retrieved</li>
<li>It never touches accounts already owned by a rep</li>
<li>Email reveals stop at a credit cap you set</li>
<li>It drafts and scores; your reps decide who to contact and send every email</li>
</ul>
""",
        "faq": [
            ("Does Signal Prospector work with HubSpot and Salesforce?", "Yes. It writes companies, scores, reasons, source links and verified contacts into either CRM, and uses Apollo for target lists and contacts."),
            ("What counts as a buying signal?", "News such as funding, acquisitions, new leaders, expansion, regulatory pressure or trouble. Which signals matter, and how much, is set in your discovery interview."),
            ("What does an AI prospecting agent cost?", "Signal Prospector is an Advanced-tier agent: an $8,250 launch package including 3 months of care, then $750 a month. AI and data credits are billed at cost by the providers."),
            ("Will it email prospects automatically?", "No. It researches, scores and finds contacts. Your reps decide who to reach out to and send every message."),
        ],
    },
]

# ---------------------------------------------------------------------------
# Integration pages  ->  /integrations/<slug>.html
# ---------------------------------------------------------------------------
INTEGRATION_PAGES = [
    {
        "slug": "hubspot",
        "tool": "HubSpot",
        "title": "Custom AI Agents for HubSpot",
        "h1": "Custom AI agents for HubSpot",
        "description": "AI agents that work inside HubSpot: prospect research, lead scoring, CRM cleanup, deal follow-ups and renewal risk. Launch packages from $2,250 with 3 months of care included.",
        "keywords": "AI automation for HubSpot, custom AI agent for HubSpot, HubSpot AI agent",
        "intro": "We install AI agents that read from and write to HubSpot, so the work shows up in the CRM fields, notes and tasks your team already uses. No new platform to learn and no separate login. Each agent runs with your own HubSpot private-app key and only writes to its own fields.",
        "agents": ["signal-prospector", "inbound-lead-researcher", "crm-hygiene", "deal-follow-up-drafter", "renewal-risk-radar", "support-ticket-triage"],
        "notes": [
            "Agents connect through a HubSpot private app with only the scopes the task needs. You can revoke the key at any time.",
            "Results are written to custom properties, notes or tasks the agent owns, never to fields your team edits.",
            "Every record is backed up before a change, and nothing is applied without your approval during the pilot.",
            "Works with HubSpot Starter, Professional or Enterprise; you don't need HubSpot's paid AI add-ons.",
        ],
        "faq": [
            ("Do I need HubSpot's AI features to use your agents?", "No. Our agents connect through HubSpot's API with your own key and use the AI provider your team already pays for, such as Claude or ChatGPT."),
            ("Can an AI agent update HubSpot records?", "Yes, but only its own properties, notes or tasks, with a backup first. During the pilot nothing is written without your approval."),
            ("How much does a HubSpot AI agent cost?", "Launch packages are $2,250 (Starter), $4,850 (Standard) or $8,250 (Advanced), each including setup and the first 3 months of care. After that, care plans are $250, $450 or $750 a month."),
        ],
    },
    {
        "slug": "salesforce",
        "tool": "Salesforce",
        "title": "Salesforce AI Automation for Small Teams",
        "h1": "Salesforce AI automation, without an enterprise project",
        "description": "Fixed-price AI agents that work inside Salesforce: prospect research, lead scoring, data cleanup and renewal risk. Launch packages from $2,250, live in about two weeks.",
        "keywords": "Salesforce AI automation, Salesforce AI agent implementation, AI agent for Salesforce",
        "intro": "Salesforce's own AI tools are built for large companies with admins and budgets to match. We install focused AI agents that do one job inside your existing Salesforce org, such as researching prospects or flagging at-risk renewals, at a fixed price and in about two weeks.",
        "agents": ["signal-prospector", "inbound-lead-researcher", "crm-hygiene", "deal-follow-up-drafter", "renewal-risk-radar"],
        "notes": [
            "Agents connect with a dedicated integration user and only the object permissions the task needs.",
            "Results go to custom fields, tasks or notes the agent owns, never to fields your team maintains.",
            "Every record is backed up before a change, and the pilot runs on 20 records first.",
            "No Salesforce add-on licenses are required; the agent uses the AI provider you already pay for.",
        ],
        "faq": [
            ("Do I need Agentforce or Einstein to use your agents?", "No. Our agents use the Salesforce API with a dedicated integration user and the AI provider your team already uses."),
            ("Is this an implementation project?", "No. Each agent is pre-built and tuned to your org through a one-hour interview, then proven on 20 records. Most go live in about two weeks."),
            ("How much does it cost?", "Launch packages are $2,250 (Starter), $4,850 (Standard) or $8,250 (Advanced), each including setup and the first 3 months of care. After that, care plans are $250, $450 or $750 a month."),
        ],
    },
    {
        "slug": "zendesk",
        "tool": "Zendesk",
        "title": "Zendesk AI Agents for Ticket Triage and Churn Risk",
        "h1": "AI agents for Zendesk: triage tickets and spot churn risk",
        "description": "AI agents that work with Zendesk: tag and route new tickets with draft replies, and read ticket history to flag customers at risk of not renewing. Launch packages from $2,250.",
        "keywords": "Zendesk AI agent, AI ticket triage, Zendesk churn risk",
        "intro": "Your support tickets hold the earliest signs of a customer about to leave, and the most repetitive work your team does. We install AI agents that read Zendesk tickets to triage new ones and to surface accounts at risk, writing results back as tags, internal notes and Slack alerts.",
        "agents": ["support-ticket-triage", "renewal-risk-radar", "customer-onboarding-tracker"],
        "notes": [
            "Agents connect with a Zendesk API token scoped to the task.",
            "Draft replies are saved as internal notes; agents never reply to customers.",
            "Every churn-risk reason links to the ticket it came from.",
        ],
        "faq": [
            ("Can the AI reply to customers in Zendesk?", "No. Support Ticket Triage drafts replies as internal notes. Your agents review and send every reply."),
            ("How does Zendesk data help predict churn?", "Renewal Risk Radar reads recent tickets for every account renewing soon, looks for patterns such as repeated complaints or urgent open issues, and cites each ticket as evidence."),
            ("How much does it cost?", "Support Ticket Triage is a Starter agent: a $2,250 launch package, then $250 a month. Renewal Risk Radar is Standard: a $4,850 launch package, then $450 a month. Both include the first 3 months of care."),
        ],
    },
    {
        "slug": "quickbooks",
        "tool": "QuickBooks",
        "title": "QuickBooks AI Automation: Invoice Checking Agent",
        "h1": "QuickBooks AI automation: catch bad invoices before the payment run",
        "description": "An AI agent that reads bills and purchase orders in QuickBooks Online, flags duplicates, overbilling and missing POs, and never changes your books. $4,850 launch package.",
        "keywords": "QuickBooks AI automation, QuickBooks invoice matching, AI accounts payable QuickBooks",
        "intro": "QuickBooks records what you owe, but it doesn't check whether you should pay it. Our Invoice Checker agent reads bills, purchase orders and vendors in QuickBooks Online and flags the invoices that need a second look before the payment run. It has read-only access, so it can't change your books.",
        "agents": ["invoice-checker", "weekly-kpi-writer"],
        "notes": [
            "Read-only connection to QuickBooks Online; CSV exports work for other accounting systems.",
            "Rules find every exception; AI only reviews fuzzy matches and can never clear a flag.",
            "A Slack summary lands before each payment run with the total recommended on hold.",
        ],
        "faq": [
            ("Can the agent change anything in QuickBooks?", "No. It has read-only access. It reports exceptions; your team decides what to pay or hold."),
            ("Does it work with QuickBooks Desktop?", "It connects directly to QuickBooks Online. For Desktop or other systems, it works from CSV exports of bills and purchase orders."),
            ("How much does it cost?", "Invoice Checker is a Standard-tier agent: a $4,850 launch package including 3 months of care, then $450 a month."),
        ],
    },
]

# Short descriptions for agents referenced from integration pages.
AGENT_BLURBS = {
    "signal-prospector": ("Signal Prospector", "Finds companies with buying signals in the news and saves verified contacts to your CRM.", "Advanced"),
    "inbound-lead-researcher": ("Inbound Lead Researcher", "Researches every new form lead, scores fit and drafts a first reply for a rep to send.", "Standard"),
    "crm-hygiene": ("CRM Hygiene", "Finds duplicates, missing fields and stale deals, then applies only the fixes you approve.", "Starter"),
    "deal-follow-up-drafter": ("Deal Follow-up Drafter", "Spots stalled deals and drafts a follow-up from the last emails and notes.", "Standard"),
    "renewal-risk-radar": ("Renewal Risk Radar", "Flags customers at risk before renewal, with evidence from tickets, notes and usage.", "Standard"),
    "support-ticket-triage": ("Support Ticket Triage", "Tags topic and urgency on new tickets, routes them and drafts a reply as an internal note.", "Starter"),
    "customer-onboarding-tracker": ("Customer Onboarding Tracker", "Checks new customers against your onboarding steps and nudges the owner when one stalls.", "Starter"),
    "invoice-checker": ("Invoice Checker", "Matches every invoice to its PO and flags duplicates, overbilling and missing POs before you pay.", "Standard"),
    "weekly-kpi-writer": ("Weekly KPI Writer", "Pulls the week's numbers and writes a plain summary of what moved and why.", "Starter"),
}
AGENT_PAGE_SLUGS = {p["slug"] for p in AGENT_PAGES}
TIER_SETUP = {"Starter": 1500, "Standard": 3500, "Advanced": 6000}
TIER_CARE = {"Starter": 250, "Standard": 450, "Advanced": 750}
TIER_LAUNCH = {"Starter": 2250, "Standard": 4850, "Advanced": 8250}

# ---------------------------------------------------------------------------
# Titles / descriptions for existing root pages (keyword first, brand last).
# ---------------------------------------------------------------------------
ROOT_META = {
    "index.html": ("Custom AI Agents for Small Business | {PlAIceholder}",
                   "Fixed-price AI agents for companies with 10 to 200 employees, inside HubSpot, Salesforce, Zendesk and QuickBooks. Launch packages from $2,250, live in about two weeks."),
    "agents.html": ("AI Agent Catalog: 13 Agents for Sales, CS & Finance | {PlAIceholder}", None),
    "how-it-works.html": ("How Our AI Agents Work: 2-Week Process | {PlAIceholder}", None),
    "pricing.html": ("AI Agent Pricing: Launch Packages From $2,250 | {PlAIceholder}",
                     "Fixed-price AI agent launch packages from $2,250, including setup and your first 3 months of care. Care plans from $250/month after that. ROI calculator included."),
    "case-study.html": ("Case Study: AI Sales Prospecting Agent in 4 Days | {PlAIceholder}", None),
    "faq.html": ("AI Agent FAQ: Cost, Safety, Data, Ownership | {PlAIceholder}", None),
    "roi.html": ("AI Agent ROI Calculator | {PlAIceholder}", None),
    "about.html": ("About {PlAIceholder}: Done-for-You AI Agents", None),
    "blog.html": ("Blog: AI Agents, SEO and AI Search | {PlAIceholder}", None),
    "contact.html": ("Book a Free 30-Minute AI Agent Call | {PlAIceholder}", None),
}

# ---------------------------------------------------------------------------
# Cost-guide blog post (fed to tools/new_post.py)
# ---------------------------------------------------------------------------
COST_POST = {
    "slug": "how-much-does-a-custom-ai-agent-cost",
    "title": "How Much Does a Custom AI Agent Cost in 2026?",
    "description": "Custom AI agents cost anywhere from $1,500 to $100,000+ to build. Here's what drives the price, what to expect to pay each month, and how to avoid overpaying.",
    "tag": "AI Agents",
    "preview": "Quotes for one AI agent range from $1,500 to six figures. Here's what actually drives the price, and what a small business should expect to pay.",
    "body_html": """<p>A custom AI agent for a small or mid-size business typically costs <strong>$1,500 to $10,000 to set up</strong> when it's built from a proven template, and <strong>$20,000 to $100,000 or more</strong> when an agency builds it from scratch. Running costs add a monthly care or support fee, often $250 to $1,500, plus AI usage that is usually a few cents per record.</p><p>The gap is mostly about how much is being invented for you. Here's how to tell what you're paying for.</p><h2>What drives the cost of an AI agent?</h2><p>Four things move the price more than anything else:</p><ol><li><strong>How many tools it touches.</strong> An agent that reads one system and writes to another is simple. One that combines a CRM, a help desk, usage data and outside news needs more connections, testing and error handling.</li><li><strong>Outside data and research.</strong> Agents that search the web or buy data credits need source checking and spending caps, which adds work.</li><li><strong>Custom build versus template.</strong> Building a new agent from scratch means paying for design, engineering and testing hours. Tuning a pre-built agent to your business takes a fraction of that.</li><li><strong>Safety and review steps.</strong> Pilots, backups, approval steps and logs cost a little more up front and save a lot later.</li></ol><h2>Typical price ranges in 2026</h2><ul><li><strong>Hiring an automation engineer:</strong> roughly $90,000 to $140,000 a year in salary.</li><li><strong>Agency custom build:</strong> published 2026 guides commonly put a production agent at $20,000 to $100,000+, with timelines of 6 to 12 weeks or more.</li><li><strong>Single-workflow agency or boutique pilot:</strong> often $1,500 to $10,000 for the build plus $500 to $1,500 a month.</li><li><strong>Pre-built agent, tuned and installed:</strong> at {PlAIceholder}, launch packages are $2,250 (Starter), $4,850 (Standard) or $8,250 (Advanced), including setup and the first 3 months of care, then $250, $450 or $750 a month.</li></ul><h2>What about monthly costs?</h2><p>Expect two ongoing costs. The first is <strong>AI usage and data credits</strong>, paid to the provider at cost. For most business agents this is a few cents per record processed. The second is <strong>maintenance</strong>. Connected tools change their APIs, AI models get retired every few months, and an agent that quietly stops finding things is worse than one that crashes. A care plan covers monitoring, fixes and tuning.</p><h2>How to avoid overpaying</h2><ul><li><strong>Start with one task.</strong> Pick the single slowest weekly task and automate that first.</li><li><strong>Ask for a fixed price.</strong> Hourly AI projects drift. A fixed scope and price protects you.</li><li><strong>Insist on a pilot.</strong> A 20-record pilot with a measured before-and-after shows whether it works before you pay for the full run.</li><li><strong>Make sure you own it.</strong> It should run in your accounts with your keys, so you're not locked in.</li><li><strong>Check what happens when tools change.</strong> Ask who fixes it and how fast.</li></ul><h2>How to estimate your return</h2><p>Multiply the people doing the task by the hours each spends per week, the share of time the agent saves and 4.33 weeks per month. Multiply by their hourly cost to get monthly savings. Divide the launch package price by weekly savings to get payback in weeks. Our <a href=\"roi.html\">ROI calculator</a> does the math for you.</p><p>If you want a fixed quote for a specific task, <a href=\"contact.html\">book a free 30-minute call</a> and we'll show you a working agent on sample data.</p>""",
    "faq": [
        {"q": "How much does it cost to build an AI agent for a small business?", "a": "A pre-built agent tuned to your business typically costs $1,500 to $10,000 to set up. A from-scratch agency build commonly runs $20,000 to $100,000 or more."},
        {"q": "What are the monthly costs of an AI agent?", "a": "AI usage and data credits, usually a few cents per record, plus a maintenance or care plan that often runs $250 to $1,500 a month."},
        {"q": "How long does it take to build an AI agent?", "a": "A pre-built agent can be live in about two weeks including a pilot. Custom agency builds often take 6 to 12 weeks or longer."},
        {"q": "Is it cheaper to hire someone to build AI agents?", "a": "Not usually for one or two agents. A US automation engineer costs roughly $90,000 to $140,000 a year in salary alone."},
    ],
}
