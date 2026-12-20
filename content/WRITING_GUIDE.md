# QuickLance blog writing guide

Every blog post on https://quicklancestudio.pythonanywhere.com lives in `content/posts/<slug>.html`.
The Flask app reads this folder automatically: a new file becomes a page at `/blog/<slug>` and is added to the sitemap. No code change is needed.

## File format

The file starts with a header, then a line with only `---`, then the article body as plain HTML.

```
title: How to Make a Freelance Invoice (Step by Step)
description: One or two sentences, 140-160 characters, that say what the reader learns. Used as the Google snippet.
date: 2026-12-18
updated: 2026-12-18
category: Invoicing
keywords: freelance invoice, how to make an invoice, invoice for freelancers
---
<p>Opening paragraph...</p>
<h2>First section</h2>
<p>...</p>
```

- `slug` = file name, lowercase words joined by hyphens, containing the main keyword. No dates in the slug.
- `category`: one of `Invoicing`, `Proposals`, `Getting Clients`, `Pricing`, `Payments`, `Freelance Business`.
- Body HTML: only `<p> <h2> <h3> <ul> <ol> <li> <strong> <em> <a> <blockquote> <table> <thead> <tbody> <tr> <th> <td> <pre>`. No `<h1>` (the page adds it from the title). No inline styles, scripts, images or iframes.

## Audience and goal

Readers are freelancers, mostly beginners and intermediates, many in Pakistan, India and other South Asian countries, working on Fiverr, Upwork, LinkedIn or with direct clients abroad. They want practical answers they can use today.

Each post must earn its place: Google AdSense rejects sites with "low value content", and Google Search ranks helpful, original pages. So:

- 1,000 to 1,500 words of real substance. No filler, no repeating the same point.
- Open with the answer or the promise in the first 2-3 sentences. No "In today's fast-paced world".
- Use concrete examples: sample numbers, a filled-in example invoice line, a sample message the reader can copy (in `<blockquote>` or `<pre>`).
- At least one list or table, and 4-7 `<h2>` sections with descriptive headings that contain natural keyword variations.
- End with a short `<h2>Frequently asked questions</h2>` section of 3-4 questions, each question as `<h3>` and answer as `<p>`.
- Plain, friendly English (short sentences; readers may speak English as a second language).

## Honesty rules (important)

- Never invent statistics, studies, quotes, prices, fees, laws or tax rates. If a number depends on a platform or country and changes over time (fees, tax, limits), say so and tell the reader to check the official source, e.g. "check Payoneer's current fee page".
- No legal, tax or financial advice framed as definite. Use "talk to a tax adviser" for tax questions.
- Do not claim QuickLance does anything it does not do. QuickLance has exactly two free tools, no signup:
  - Invoice generator (`/invoice-generator`): name, email, client, due date, 10 currencies (PKR, USD, EUR, GBP, AED, SAR, CAD, AUD, INR, QAR), payment method (Bank Transfer/IBAN, JazzCash/EasyPaisa, Payoneer, Wise, PayPal, Fiverr/Upwork escrow) and account details, optional logo, line items with qty and rate, discount %, tax %, print or save as PDF via the browser.
  - Proposal writer (`/proposal-writer`): your name, client name, project title, skills, delivery days, budget, tone (professional, friendly, bold); outputs a draft to copy.
- Do not copy text from other websites.

## Links

- Link to the relevant QuickLance tool 1-2 times where it truly helps, with descriptive anchor text: `<a href="/invoice-generator">free invoice generator</a>`.
- Link to 2-3 other posts on this blog with `/blog/<slug>` where relevant. Existing posts are the files in `content/posts/`.
- External links only to official sources (e.g. upwork.com help pages, fiverr.com, payoneer.com, wise.com, fbr.gov.pk) and only when useful; write the full URL.

## Checklist before saving

1. Header complete, description 140-160 characters.
2. 1,000+ words, 4+ `<h2>`, FAQ at the end.
3. No invented facts or numbers presented as current.
4. Tool and internal links work (`/invoice-generator`, `/proposal-writer`, `/blog/<existing-slug>`).
5. Valid HTML: every tag closed.
