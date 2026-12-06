"""Generate the SD solution pages from about.html's skeleton.

Run from anywhere:  python3 docs/build_solution_pages.py .   (from the site folder)
Writes <slug>.html for each page in PAGES. Re-runnable: it always rebuilds
from about.html (head, sprite, footer) and index.html (full nav + menu).
"""
import html, json, re, sys
from pathlib import Path

SITE = Path(sys.argv[1]).expanduser()
BASE = "https://synoradigitals.com"

about = (SITE / "about.html").read_text()
index = (SITE / "index.html").read_text()
nl = "\r\n" if "\r\n" in about else "\n"
about = about.replace("\r\n", "\n")
index = index.replace("\r\n", "\n")

SEP = re.search(r'  <div class="sep" aria-hidden="true">.*?</div>\n', about).group(0)
HEAD_END = about.index("</head>")
NAV_A = about.index("<nav>"); NAV_A_END = about.index("</nav>") + len("</nav>")
MM_A = about.index('<div class="mmask"'); MM_A_END = about.index("<svg", MM_A)
NAV_I = index.index("<nav>"); NAV_I_END = index.index("</nav>") + len("</nav>")
MM_I = index.index('<div class="mmask"'); MM_I_END = index.index("<svg", MM_I)
CARD = about.index('<div class="page-card" role="main">')
FOOT = about.index("<!-- FOOTER -->")

e = lambda s: html.escape(s, quote=True)

def rich(s):
    """Copy uses plain text plus [label](/path) links; escape the rest."""
    out, pos = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", s):
        out.append(e(s[pos:m.start()]).replace("&#x27;", "&rsquo;"))
        out.append(f'<a href="{m.group(2)}">{e(m.group(1))}</a>')
        pos = m.end()
    out.append(e(s[pos:]).replace("&#x27;", "&rsquo;"))
    return "".join(out)

def plain(s):
    return re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)

STEPS = [
    ("A free consultation", "A call about where your week goes and what eats the most time."),
    ("A clear proposal", "Scope, price and timeline in writing, before we build anything."),
    ("Built, then live", "Tested on your real cases and handed over with documentation, with ongoing support if you want it."),
]

PAGES = [
  dict(
    slug="ai-workflow-automation",
    title="AI Workflow Automation for Small Businesses | Synora Digitals",
    desc="Done-for-you AI workflow automation. We connect your email, CRM, calendar and invoicing so routine work runs on its own. Book a free consultation.",
    service="AI workflow automation",
    h1=("AI workflow automation,", "built and run for you."),
    lead="We map the repetitive work in your week, then build automations that do it, connected to your email, CRM, calendar and invoicing wherever they allow it.",
    what_h="What it takes off your plate",
    what=[
      ("Lead intake", "Form fills, emails and calls land in your CRM with the right owner, tags and next step. No copy and paste."),
      ("Follow-ups", "Quotes, proposals and unanswered messages get a timely nudge in your voice, on a schedule you set."),
      ("Admin and paperwork", "Invoices, intake forms, onboarding emails and document filing happen the moment the trigger does."),
      ("Reporting", "The numbers you check every Monday arrive on their own, in one place."),
      ("AI where it pays", "Reading documents, sorting messages and drafting replies, with a person approving anything that matters."),
    ],
    who=["Service businesses", "Agencies", "Consultants", "Clinics and studios", "Real estate teams", "Online stores"],
    faq=[
      ("What is AI workflow automation?", "Software that moves work between your tools and makes simple decisions along the way, so a task that took a person ten clicks happens on its own. The AI reads, sorts and drafts; the automation moves, updates and files."),
      ("Do I have to replace my software?", "Not unless it's necessary. We build on the tools you already use wherever they allow it. Some don't give automation the access it needs; if yours is one of them, we explain why and what the options cost before anything changes."),
      ("How long does setup take?", "It depends on the workflow and how well your tools connect. We start with one small, high-value piece so you see results early, and your proposal gives a realistic timeline before any work begins."),
      ("Do I need technical skills?", "No. We build, test and document everything, and you approve each step in plain language. Day to day, it just runs."),
      ("What if something breaks?", "Defects in our work are fixed at no charge within the period set out in your proposal. After that, ongoing monitoring and maintenance is available, and you reach a person who knows your setup."),
      ("How much does it cost?", "It depends on the scope. Every project is priced in a written proposal you approve before we start, so there are no surprises. The [consultation](/consult) is free."),
    ],
  ),
  dict(
    slug="ai-receptionist",
    title="AI Receptionist for Small Businesses | Synora Digitals",
    desc="An AI receptionist that answers every call, books appointments, answers common questions and passes urgent calls to a person. Set up and managed for you.",
    service="AI receptionist",
    h1=("Every call answered.", "Even the ones you'd miss."),
    lead="An AI receptionist that picks up when you can't. It answers questions, books appointments and passes the calls that need you to a person.",
    what_h="What it does on every call",
    what=[
      ("Picks up straight away", "Day, night and weekends, in a natural voice, with your business name and your answers."),
      ("Books appointments", "Where your calendar connects, it checks real availability and books, moves or cancels appointments."),
      ("Answers the usual questions", "Hours, services, price ranges, what to bring. You decide exactly what it says."),
      ("Hands off to a person", "Urgent calls, unhappy callers and anything it isn't sure about are transferred, or you get a summary right away."),
      ("Writes it all down", "Every call lands in your CRM or inbox with a short summary, so nothing depends on memory."),
    ],
    who=["Home services", "Clinics and dental offices", "Salons and spas", "Law and accounting firms", "Real estate", "Restaurants"],
    faq=[
      ("What is an AI receptionist?", "A voice assistant that answers your business line, talks with callers in plain language and takes action: booking an appointment, answering a question or transferring the call."),
      ("Will callers know it's AI?", "We recommend it says so up front, in a friendly line you approve. Callers can ask for a person at any time."),
      ("Can it use my current phone number?", "Usually, yes. Most phone providers support call forwarding, so callers keep dialing the number they know: all the time, after hours or only when nobody picks up. We confirm it for your provider in the consultation."),
      ("Does it work with my calendar?", "In most cases, yes. It books into the calendar or booking system you already use and only offers times that are actually free. If yours can't connect, we'll say so in the consultation."),
      ("What happens with urgent calls?", "You set the rules: what counts as urgent, who gets it and when. Those calls go straight to a person."),
      ("How is it different from an answering service?", "It picks up straight away and can write every call into your systems. For conversations that need a human, it still hands off. Pair it with [missed call text back](/missed-call-text-back) to catch anything that slips through."),
    ],
  ),
  dict(
    slug="missed-call-text-back",
    title="Missed Call Text Back, Set Up for You | Synora Digitals",
    desc="Missed call text back for busy service businesses: every missed call gets an instant text, so the lead stays with you instead of calling the next business.",
    service="Missed call text back",
    h1=("Missed a call?", "They get a text right away."),
    lead="When you can't pick up, the caller gets a friendly text straight away, and the conversation carries on by text until you're free.",
    what_h="What happens after a missed call",
    what=[
      ("A quick reply", "A text goes out right after the missed call, so the caller knows they've been heard."),
      ("The lead stays yours", "The caller replies with what they need, and it's waiting for you instead of a voicemail nobody checks."),
      ("A head start", "Optionally it asks the next question or sends your booking link, so the job is half set up when you call back."),
      ("Everything logged", "Every missed call and text thread lands in your CRM or inbox, tagged and ready."),
      ("One gentle follow-up", "No reply? A short reminder goes out later, then it stops. Never spammy."),
    ],
    who=["Contractors and trades", "Cleaning and moving", "Auto repair", "Salons", "Any team that's on the job all day"],
    faq=[
      ("How does missed call text back work?", "When a call to your business goes unanswered, the caller automatically gets a short text you've approved, with a booking link if you like. Their reply comes straight to you."),
      ("Does it text from my business number?", "Where your phone provider supports it, yes. Otherwise it uses a dedicated business number. We check which in the consultation."),
      ("Is texting callers allowed?", "We set it up to follow the messaging rules that apply to your business: texts only to people who called you, clear opt-out wording and no marketing blasts."),
      ("What should the text say?", "Short and human: who you are, that you'll call back, and one question or a booking link. We draft it with you."),
      ("Can it work with an AI receptionist?", "Yes. Many businesses start with text back and add an [AI receptionist](/ai-receptionist) later, or run both: the receptionist answers, and text back catches anything that slips through."),
      ("How fast can it be live?", "It depends on your phone setup, but it's usually one of the quicker automations to set up. Your proposal gives a realistic timeline."),
    ],
  ),
  dict(
    slug="ai-crm-automation",
    title="AI CRM Automation for Small Businesses | Synora Digitals",
    desc="CRM automation that keeps your pipeline up to date on its own: new leads, follow-ups, deal stages and reports, connected to your other tools.",
    service="AI CRM automation",
    h1=("A CRM that updates itself.", "Finally."),
    lead="We connect your CRM to your forms, inbox, calendar and invoicing wherever they allow it, so records stay complete with far less typing the same thing twice.",
    what_h="What runs on its own",
    what=[
      ("New leads, in automatically", "From forms, email, calls and ads, with duplicates merged and the right owner assigned."),
      ("Follow-ups on schedule", "Tasks and reminder emails trigger from deal stages, so leads are far less likely to go cold."),
      ("Stages that move themselves", "A booked call, a sent quote or a paid invoice updates the deal without a manual click."),
      ("AI notes and summaries", "Calls and email threads summarized onto the record, with the next steps pulled out."),
      ("Reports without spreadsheets", "Pipeline, win rate and response times, ready every week."),
    ],
    who=["Sales teams", "Agencies", "Consultants", "Real estate teams", "Service businesses"],
    faq=[
      ("What is CRM automation?", "Rules and AI that handle your CRM's data entry and follow-up: creating records, updating stages, assigning tasks and sending reminders whenever something happens."),
      ("Which CRMs do you work with?", "Most popular CRMs that can connect to other tools. If you don't have one yet, we'll recommend the simplest fit for your size."),
      ("Do we have to change how we sell?", "No. We automate the process you already use, then suggest small improvements once the basics run."),
      ("What about our messy existing data?", "We clean up duplicates and missing fields as part of setup: on a small sample first, and with your approval before anything changes in bulk."),
      ("Is our customer data safe?", "We work through your own accounts with the least access needed, and credentials stay in encrypted storage. [Read exactly how](/policies)."),
      ("How much time will it save?", "It depends on your volume. In the free consultation we estimate it from your own numbers, before you commit to anything."),
    ],
  ),
  dict(
    slug="appointment-reminders",
    title="Automated Appointment Reminders | Synora Digitals",
    desc="Automated appointment reminders by text and email: confirmations, reminders and easy rescheduling that help reduce no-shows, connected to your calendar.",
    service="Automated appointment reminders",
    h1=("Fewer no-shows.", "No reminder calls."),
    lead="Confirmations, reminders and rescheduling by text and email, sent automatically from your calendar or booking system.",
    what_h="What your clients receive",
    what=[
      ("An instant confirmation", "The moment a booking is made, the client gets the details."),
      ("Reminders on your timing", "Sent when you choose, such as the day before and an hour before."),
      ("Easy replies", "Where your booking system allows it, clients confirm, cancel or reschedule by replying, and your calendar updates."),
      ("Gaps filled", "A cancellation can trigger a message to your waitlist, so the slot doesn't sit empty."),
      ("A follow-up after", "A thank-you, a review request or a nudge to rebook once the visit is done."),
    ],
    who=["Clinics and dental offices", "Salons and spas", "Fitness studios", "Consultants", "Home services"],
    faq=[
      ("What is appointment reminder software?", "A system that sends confirmations and reminders automatically, by text or email, based on what's in your calendar. We set it up and connect it for you, instead of handing you another app to learn."),
      ("Text or email?", "Both, if you like. Texts are read fastest; email carries more detail. We set the mix for each type of appointment."),
      ("Will it work with my booking system?", "In most cases, yes. We connect to the calendar or booking tool you already use. If yours can't connect, we'll say so in the consultation."),
      ("Can clients reschedule themselves?", "Where your booking system allows it, yes. A reply or a link lets them pick a new time from your real availability, and the old slot opens up."),
      ("How many reminders should we send?", "Usually two: one the day before and one shortly before the appointment. We tune it to your no-show pattern."),
      ("Who writes the messages?", "We draft every message with you, in your tone, and nothing is sent until you've approved it."),
    ],
  ),
]

NAMES = {
  "ai-workflow-automation": "AI workflow automation",
  "ai-receptionist": "AI receptionist",
  "missed-call-text-back": "Missed call text back",
  "ai-crm-automation": "AI CRM automation",
  "appointment-reminders": "Appointment reminders",
}

PAGE_CSS = ""

def jsonld(p):
    graph = [
      {"@type": "Organization", "@id": BASE + "/#org", "name": "Synora Digitals", "url": BASE + "/",
       "logo": BASE + "/assets/img/logo-light.png", "foundingDate": "2026"},
      {"@type": "Service", "name": p["service"], "serviceType": p["service"],
       "description": p["desc"], "url": f"{BASE}/{p['slug']}", "provider": {"@id": BASE + "/#org"}},
      {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
        for q, a in p["faq"]]},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": BASE + "/services"},
        {"@type": "ListItem", "position": 3, "name": NAMES[p["slug"]], "item": f"{BASE}/{p['slug']}"}]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)

def head(p):
    h = about[:HEAD_END]
    h = h.replace('<html lang="en">', '<html lang="en-US">')
    h = re.sub(r"<title>.*?</title>", f"<title>{e(p['title'])}</title>", h)
    h = re.sub(r'(<meta (?:name|property)="(?:description|og:description|twitter:description)" content=")[^"]*"',
               lambda m: m.group(1) + e(p["desc"]) + '"', h)
    h = re.sub(r'(<meta (?:property|name)="(?:og:title|twitter:title)" content=")[^"]*"',
               lambda m: m.group(1) + e(p["title"]) + '"', h)
    h = h.replace(f"{BASE}/about", f"{BASE}/{p['slug']}")
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">\n' + jsonld(p) + "\n</script>", h, flags=re.S)
    h = h.replace("<style>\n", "<style>" + PAGE_CSS, 1)
    assert "/about" not in h.split("<style>")[0].replace("about.html", ""), "stray about URL"
    return h

def body(p):
    what = "\n".join(f"        <li><div><b>{rich(t)}</b><span>{rich(d)}</span></div></li>" for t, d in p["what"])
    steps = "\n".join(f"        <li><b>{e(t)}</b><span>{rich(d)}</span></li>" for t, d in STEPS)
    who = "\n".join(f"        <span>{e(w)}</span>" for w in p["who"])
    faq = "\n".join(f"        <li><b>{rich(q)}</b><span>{rich(a)}</span></li>" for q, a in p["faq"])
    rel = "\n".join(f'        <a href="/{s}">{e(n)}</a>' for s, n in NAMES.items() if s != p["slug"])
    return f"""<div class="page-card" role="main">
  <header class="v-hero">
    <h1>{rich(p['h1'][0])}<br><span class="ac">{rich(p['h1'][1])}</span></h1>
    <p>{rich(p['lead'])}</p>
  </header>

  <section class="v-sec">
    <div class="v-wrap">
      <h2 class="v-h2">{e(p['what_h'])}</h2>
      <div class="v-gap"></div>
      <ol class="prin">
{what}
      </ol>
    </div>
  </section>

{SEP}
  <section class="v-sec">
    <div class="v-wrap">
      <h2 class="v-h2">How we set it up</h2>
      <div class="v-gap"></div>
      <ol class="v-steps">
{steps}
      </ol>
      <div class="v-gap"></div>
      <p class="v-lead">Built for</p>
      <div class="v-gap" style="height:max(12px,calc(1.4 * var(--u)))"></div>
      <div class="never">
{who}
      </div>
    </div>
  </section>

{SEP}
  <section class="v-sec">
    <div class="v-wrap">
      <h2 class="v-h2">Questions, answered</h2>
      <div class="v-gap"></div>
      <ul class="qa">
{faq}
      </ul>
    </div>
  </section>

{SEP}
  <section class="v-sec">
    <div class="v-wrap">
      <p class="v-lead">More we automate</p>
      <div class="v-gap" style="height:max(12px,calc(1.4 * var(--u)))"></div>
      <div class="rel">
{rel}
        <a href="/services">All services</a>
      </div>
    </div>
  </section>

{SEP}
  <section class="v-cta">
    <h2>Find out what you could hand off.</h2>
    <div class="row"><a class="v-btn solid" href="/consult">Book a free consultation</a></div>
  </section>
</div>
"""

for p in PAGES:
    doc = (head(p) + about[HEAD_END:NAV_A] + index[NAV_I:NAV_I_END] + about[NAV_A_END:MM_A]
           + index[MM_I:MM_I_END] + about[MM_A_END:CARD] + body(p) + about[FOOT:])
    doc = doc.replace("<!-- ═══ NAV — About page: About pill → Home ═══ -->", "<!-- ═══ NAV ═══ -->")
    (SITE / f"{p['slug']}.html").write_text(doc.replace("\n", nl))
    words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>|<svg.*?</svg>", "", body(p), flags=re.S)).split())
    print(f"{p['slug']}.html  {words} words  title {len(p['title'])} chars  desc {len(p['desc'])} chars")
