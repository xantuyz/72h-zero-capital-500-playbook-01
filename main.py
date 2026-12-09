#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt: a solo developer with $0
upfront capital and an AI coding assistant earns a first $500 in 72 hours,
paid on delivery. Every step names the platform, the buyer and their pain
point, the deliverable, the price, and the exact outreach script.

Stdlib only, no network, deterministic: two runs write byte-identical files.
Usage: python3 main.py [output_dir]  (default /output)
"""

import os
import sys

PLAYBOOK = (
    "72H: $0 TO $500. Solo dev, build each job with your AI assistant. "
    "$0 upfront. Paid on delivery.\n"
    "1. H0-24 Contra.com: SaaS founders, landing page converts under 1%. "
    "Rebuild it in 24h. $150. Post: 'I rebuild your landing page, signup above "
    "the fold, $150, pay only when live. Send your URL.'\n"
    "2. H24-48 Gmail cold email to dentists on Google Maps: clinics missing "
    "after-hours calls. Missed-call booking page in 24h. $150. Send: 'Hi Dr "
    "[Name], missed calls cost you bookings. I build a page texting missed "
    "callers a booking link, live in 24h, $150. Reply YES.'\n"
    "3. H48-60 Fiverr Buyer Requests: slow Shopify stores losing sales. Speed fix "
    "in 24h. $125 ($100 net, 20% fee). Send: 'Your store loads in 6s and "
    "bleeds checkouts. I cut it under 2.5s in 24h for $125, pay only if faster.'\n"
    "4. H60-72 Reddit r/forhire: firms with a broken WordPress checkout. Fix in a "
    "day. $100. Post: 'I fix your broken WordPress checkout in 24h, $100. DM your URL.'\n"
    "TOTAL: $150+$150+$100+$100=$500 by H72."
)


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = PLAYBOOK.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    print(f"wrote {path} ({len(PLAYBOOK)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
