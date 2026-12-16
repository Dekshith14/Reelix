"""Policy pages payment gateways (Razorpay etc.) require: terms, privacy, refunds, shipping/delivery, contact.

Business details come from environment variables (set them in .env on the server), so no personal
data lives in the code:
    CLIPCUTTER_BUSINESS_NAME, CLIPCUTTER_EMAIL, CLIPCUTTER_PHONE, CLIPCUTTER_ADDRESS
"""
from __future__ import annotations

import html
import os

UPDATED = "19 November 2026"

LOGO_SVG = (
    '<svg width="24" height="24" viewBox="0 0 64 64" fill="none" style="vertical-align:middle;margin-right:8px">'
    '<rect x="2" y="2" width="60" height="60" rx="14" fill="#19191b" stroke="rgba(237,237,237,0.14)" stroke-width="2"/>'
    '<rect x="19" y="13" width="26" height="38" rx="4" stroke="#ededed" stroke-width="3"/>'
    '<path d="M28 25l10 7-10 7V25z" fill="#7c5cff"/>'
    '<path d="M14 40l36-16" stroke="#7c5cff" stroke-width="2.5" stroke-linecap="round"/>'
    '</svg>'
)


def _biz() -> dict:
    return {
        "name": os.environ.get("CLIPCUTTER_BUSINESS_NAME", "REELIX"),
        "email": os.environ.get("CLIPCUTTER_EMAIL", "support@example.com"),
        "phone": os.environ.get("CLIPCUTTER_PHONE", ""),
        "address": os.environ.get("CLIPCUTTER_ADDRESS", ""),
    }


def _pages(b: dict) -> dict[str, tuple[str, str]]:
    n, e = html.escape(b["name"]), html.escape(b["email"])
    return {
        "terms": ("Terms of Service", f"""
<p>These terms apply to the REELIX website and app (the "Service") operated by <b>{n}</b>. By creating an account you agree to them.</p>
<h2>1. The Service</h2><p>REELIX finds highlights in videos you link to and turns them into short vertical clips. Finding moments is free.
Making a clip uses one credit from your monthly plan.</p>
<h2>2. Your account</h2><p>You are responsible for your account and password. One person per account. We may suspend accounts that abuse the
Service, try to get around limits, or break these terms.</p>
<h2>3. Content and rights</h2><p>You may only clip and publish content you own or have permission to use (for example, your own streams or a
creator's official clipper program). You are fully responsible for what you clip and post. We act on valid copyright notices sent to {e}.</p>
<h2>4. Plans and payments</h2><p>Paid plans are billed monthly or yearly in advance, in Indian Rupees, through our payment partner. Plans renew
automatically until you cancel. Unused credits don't roll over to the next month. Prices may change with 30 days' notice for the next billing period.</p>
<h2>5. Availability</h2><p>We work to keep the Service running but don't guarantee it will always be available or error-free. Clips are stored
for 7 days. Please download what you want to keep.</p>
<h2>6. Liability</h2><p>To the extent the law allows, our total liability for any claim is limited to the amount you paid us in the 3 months
before the claim.</p>
<h2>7. Changes and law</h2><p>We may update these terms. We will post the new date on this page. These terms are governed by the laws of India.</p>
<p>Questions: {e}</p>"""),
        "privacy": ("Privacy Policy", f"""
<p>This policy explains what <b>{n}</b> collects when you use REELIX and why.</p>
<h2>What we collect</h2><ul>
<li><b>Account:</b> your email address and a securely hashed password (we never see your password).</li>
<li><b>Usage:</b> the video links you add, the clips you make, and your plan and usage counts.</li>
<li><b>Payments:</b> handled by our payment partner (Razorpay). We don't store card or bank details.</li>
<li><b>Technical:</b> a login cookie to keep you signed in, and standard server logs (IP address, time) for security.</li></ul>
<h2>How we use it</h2><p>To run the Service, enforce plan limits, prevent abuse, and contact you about your account. We don't sell your data.</p>
<h2>Retention</h2><p>Clips are deleted after 7 days. Video analysis is deleted after 30 days. Your account data is kept until you ask us to delete it.</p>
<h2>Third parties</h2><p>Video previews are embedded from YouTube (youtube-nocookie.com). Payments are processed by Razorpay under their own privacy policy.</p>
<h2>Your rights</h2><p>You can ask for a copy of your data or ask us to delete your account by emailing {e}.</p>"""),
        "refunds": ("Refund & Cancellation Policy", f"""
<h2>Cancellation</h2><p>You can cancel a paid plan anytime. You keep your plan until the end of the period you already paid for. After that it
won't renew and your account moves to the Free plan.</p>
<h2>Refunds</h2><ul>
<li>Clips that fail are refunded automatically as credits.</li>
<li>If you were charged twice, or charged after cancelling, email {e} within 7 days and we'll refund the extra charge in full.</li>
<li>If the Service didn't work for you and you used fewer than 3 clips of a new paid plan, you can ask for a full refund within 7 days of payment.</li>
<li>Otherwise, payments for a period that has started are not refunded.</li></ul>
<p>Approved refunds go back to the original payment method within 5–7 working days.</p>"""),
        "shipping": ("Shipping & Delivery Policy", f"""
<p>REELIX is a fully online service. Nothing is shipped physically.</p>
<p>Your plan is active as soon as the payment succeeds, and the clips you make are delivered in your account (My clips → Download), usually
within a few minutes. If a paid plan isn't active within 30 minutes of payment, email {e} and we'll fix it the same day.</p>"""),
        "contact": ("Contact Us", f"""
<p>We're happy to help with your account, plans, payments or anything else.</p>
<ul><li><b>Email:</b> <a href="mailto:{e}">{e}</a></li>
{f'<li><b>Phone:</b> {html.escape(b["phone"])}</li>' if b["phone"] else ''}
{f'<li><b>Address:</b> {html.escape(b["address"])}</li>' if b["address"] else ''}
<li><b>Business:</b> {n}</li></ul>
<p>We usually reply within 24 hours on working days.</p>"""),
    }


def render(page: str) -> str | None:
    pages = _pages(_biz())
    if page not in pages:
        return None
    title, body = pages[page]
    links = " · ".join(f'<a href="/legal/{k}">{v[0].split(" ")[0] if k != "refunds" else "Refunds"}</a>' for k, v in pages.items())
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · REELIX</title><link rel="icon" href="/static/icon.svg">
<style>:root{{--bg:#141415;--txt:#ededed;--mut:#a1a1a6;--acc:#9d85ff;--line:rgba(237,237,237,.08)}}
body{{margin:0;background:var(--bg);color:var(--txt);font:400 15px/1.65 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}}
main{{max-width:760px;margin:auto;padding:32px 24px 64px}} a{{color:var(--acc)}} h1{{font-size:32px;font-weight:500;line-height:1.15;letter-spacing:-.02em;margin:24px 0 8px}}
h2{{font-size:18px;font-weight:500;margin:28px 0 8px}} p,li{{color:var(--mut)}} .up{{color:#85858b;font-size:13px}}
nav{{display:flex;align-items:center;flex-wrap:wrap;gap:12px;border-bottom:1px solid var(--line);padding-bottom:16px;font-size:14px}} .logo{{display:inline-flex;align-items:center;font-weight:600;color:var(--txt);text-decoration:none;margin-right:12px}}
footer{{margin-top:48px;border-top:1px solid var(--line);padding-top:16px;font-size:13px;color:#85858b}}</style></head>
<body><main><nav><a class="logo" href="/">{LOGO_SVG}REELIX</a> <span>{links}</span></nav>
<h1>{title}</h1><div class="up">Last updated: {UPDATED}</div>{body}
<footer>© 2026 {html.escape(_biz()["name"])} · <a href="/legal/contact">Contact</a></footer></main></body></html>"""
