from flask import Flask, render_template, request, redirect, url_for, Response, abort, send_from_directory
from datetime import datetime
import random
import json
import os
import re

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'stats.json')
POSTS_DIR = os.path.join(BASE_DIR, 'content', 'posts')

SITE = "https://quicklancestudio.pythonanywhere.com"
SITE_NAME = "QuickLance"
CONTACT_EMAIL = "tayyababid86@gmail.com"
LASTMOD = "2026-12-18"

# Google AdSense: after AdSense gives you a publisher id, paste it here, e.g. "ca-pub-1234567890123456".
# The AdSense script is then added to every page and /ads.txt is served automatically.
ADSENSE_CLIENT = "ca-pub-9725598464878052"

# Adsterra: small banners plus one labelled sponsored link (templates/_ads.html).
# Set ADSTERRA_ENABLED = False to remove them from every page.
# Off since 2026-12-24: adult ads are on for this site at Adsterra and AdSense is reviewing it.
# /ad-frame below keeps working, because the downloader site shows its banner through it. To bring our own
# banner back, also set PARTNER_ADS_ENABLED = True in the downloader's app.py.
ADSTERRA_ENABLED = False
# The banner is loaded from the partner site's address and theirs from ours (/ad-frame), because the ad
# script needs allow-same-origin to work and must never get that on the page with the invoice form.
AD_HOST = "https://bauval.org/22/"
AD_PARTNER = os.environ.get("AD_PARTNER", "https://tayyabsdownloader.pythonanywhere.com")
AD_FRAME_UNITS = {"desktop": ("b4d347582a213efe950a5e8aafb1c5d7", 468, 60), "mobile": ("9bc83ad62196774f310b06a78f0d4235", 320, 50)}  # downloader units
ADSTERRA = {
    'units': {'desktop': (None, 468, 60), 'mobile': (None, 320, 50)},  # our own banner, served by the partner
    'partner': AD_PARTNER,
    'smartlink': 'https://araplhn.org/4/c13ab552ff4a159dbf515f10d17eadb6',
}


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'visitors': 0, 'reviews': []}


def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


# ---------- Blog posts (content/posts/<slug>.html) ----------
_posts_cache = {'key': None, 'posts': []}


def _parse_post(path, slug):
    with open(path, 'r', encoding='utf-8') as f:
        raw = f.read()
    header, sep, body = raw.partition('\n---\n')
    if not sep:
        return None
    meta = {}
    for line in header.splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            meta[k.strip().lower()] = v.strip()
    if not meta.get('title'):
        return None
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    date = meta.get('date', LASTMOD)
    return {
        'slug': slug,
        'path': f'/blog/{slug}',
        'title': meta['title'],
        'description': meta.get('description', ''),
        'date': date,
        'updated': meta.get('updated', date),
        'category': meta.get('category', 'Freelancing'),
        'keywords': meta.get('keywords', ''),
        'body': body.strip(),
        'words': words,
        'minutes': max(1, round(words / 200)),
        'date_human': datetime.strptime(date, '%Y-%m-%d').strftime('%d %b %Y'),
    }


def get_posts():
    """All posts, newest first. Re-read only when files change."""
    if not os.path.isdir(POSTS_DIR):
        return []
    files = sorted(f for f in os.listdir(POSTS_DIR) if f.endswith('.html'))
    key = tuple((f, os.path.getmtime(os.path.join(POSTS_DIR, f))) for f in files)
    if key != _posts_cache['key']:
        posts = []
        for f in files:
            post = _parse_post(os.path.join(POSTS_DIR, f), f[:-5])
            if post:
                posts.append(post)
        posts.sort(key=lambda p: (p['date'], p['title']), reverse=True)
        _posts_cache.update(key=key, posts=posts)
    return _posts_cache['posts']


# ---------- Page metadata ----------
PAGES = {
    'home': {
        'path': '/', 'tab': 'invoice', 'h1': 'QuickLance',
        'title': 'QuickLance: Free Invoice Generator & Proposal Writer for Freelancers',
        'description': 'Create professional freelancer invoices in PKR, USD, EUR or GBP and write client proposals in minutes. Free online tools and guides, no signup.',
    },
    'invoice': {
        'path': '/invoice-generator', 'tab': 'invoice', 'h1': 'Free Invoice Generator',
        'title': 'Free Invoice Generator for Freelancers (PDF) | QuickLance',
        'description': 'Make a professional invoice with items, discount, tax and payment details. Choose PKR, USD, EUR, GBP and more, then print or save as PDF.',
    },
    'proposal': {
        'path': '/proposal-writer', 'tab': 'proposal', 'h1': 'Freelance Proposal Writer',
        'title': 'Freelance Proposal Writer for Fiverr & Upwork | QuickLance',
        'description': 'Write a client proposal for Fiverr, Upwork or email in seconds. Pick a professional, friendly or bold tone, add your skills and budget, then copy it.',
    },
}

INFO_PAGES = {
    'about': {'path': '/about', 'title': 'About QuickLance | Free Tools for Freelancers',
              'description': 'QuickLance makes free, simple invoicing and proposal tools and practical guides for freelancers working on Fiverr, Upwork and with direct clients.'},
    'contact': {'path': '/contact', 'title': 'Contact QuickLance',
                'description': 'Contact the QuickLance team with questions, feedback, bug reports or article suggestions. We reply by email.'},
    'privacy': {'path': '/privacy-policy', 'title': 'Privacy Policy | QuickLance',
                'description': 'How QuickLance handles your data, cookies, and third-party advertising including Google AdSense, and how to opt out of personalised ads.'},
    'terms': {'path': '/terms', 'title': 'Terms of Use | QuickLance',
              'description': 'The terms that apply when you use the QuickLance invoice generator, proposal writer and blog.'},
    'disclaimer': {'path': '/disclaimer', 'title': 'Disclaimer | QuickLance',
                   'description': 'QuickLance tools and articles are general information, not legal, tax or financial advice. Read the full disclaimer.'},
}


@app.context_processor
def inject_globals():
    return {'site': SITE, 'site_name': SITE_NAME, 'contact_email': CONTACT_EMAIL,
            'adsense_client': ADSENSE_CLIENT,
            'adsterra': ADSTERRA if ADSTERRA_ENABLED else None, 'current_year': datetime.now().year}


# ---------- Tool pages ----------
def render_page(page_key):
    data = load_data()
    invoice_data = None
    form_data = {}
    proposal_text = None
    active_tab = PAGES[page_key]['tab']

    if request.method == 'POST':
        form_type = request.form.get('form_type')

        if form_type == 'review':
            # Honeypot: real people never fill the hidden "website" field.
            if request.form.get('website'):
                return redirect(PAGES[page_key]['path'])
            reviewer = request.form.get('reviewer_name', '').strip()[:60] or 'Anonymous User'
            try:
                rating = min(5, max(1, int(request.form.get('rating', 5))))
            except ValueError:
                rating = 5
            comment = request.form.get('review_comment', '').strip()[:500]
            if comment and not re.search(r'https?://|www\.', comment, re.I):
                data['reviews'].insert(0, {
                    'name': reviewer,
                    'rating': rating,
                    'comment': comment,
                    'date': datetime.now().strftime("%d %b, %Y")
                })
                data['reviews'] = data['reviews'][:100]
                save_data(data)
            return redirect(PAGES[page_key]['path'] + '#reviews-section')

        elif form_type == 'invoice':
            active_tab = 'invoice'
            freelancer_name = request.form.get('freelancer_name', '')
            freelancer_email = request.form.get('freelancer_email', '')
            client_name = request.form.get('client_name', '')
            due_date = request.form.get('due_date', '')
            currency = request.form.get('currency', 'PKR')
            payment_method = request.form.get('payment_method', '')
            payment_details = request.form.get('payment_details', '')
            try:
                tax_percent = float(request.form.get('tax', 0) or 0)
                discount_percent = float(request.form.get('discount', 0) or 0)
            except ValueError:
                tax_percent = discount_percent = 0.0

            descriptions = request.form.getlist('description[]')
            quantities = request.form.getlist('quantity[]')
            rates = request.form.getlist('rate[]')

            items = []
            raw_items = []
            subtotal = 0
            for desc, qty, rate in zip(descriptions, quantities, rates):
                if desc.strip():
                    try:
                        q = float(qty or 1)
                        r = float(rate or 0)
                    except ValueError:
                        continue
                    total = q * r
                    subtotal += total
                    q_clean = int(q) if q.is_integer() else q
                    items.append({
                        'description': desc,
                        'quantity': q_clean,
                        'rate': f"{r:,.2f}",
                        'total': f"{total:,.2f}"
                    })
                    raw_items.append({'description': desc, 'quantity': q_clean, 'rate': r})

            discount_amount = (subtotal * discount_percent) / 100
            after_discount = subtotal - discount_amount
            tax_amount = (after_discount * tax_percent) / 100
            grand_total = after_discount + tax_amount

            form_data = {
                'freelancer_name': freelancer_name,
                'freelancer_email': freelancer_email,
                'client_name': client_name,
                'due_date': due_date,
                'currency': currency,
                'payment_method': payment_method,
                'payment_details': payment_details,
                'tax': tax_percent,
                'discount': discount_percent,
                'raw_items': raw_items
            }

            invoice_data = {
                'invoice_no': f"INV-{random.randint(1000, 9999)}",
                'date': datetime.now().strftime("%d %b, %Y"),
                'due_date': due_date,
                'freelancer_name': freelancer_name,
                'freelancer_email': freelancer_email,
                'client_name': client_name,
                'currency': currency,
                'payment_method': payment_method,
                'payment_details': payment_details,
                'line_items': items,
                'subtotal': f"{subtotal:,.2f}",
                'discount_percent': discount_percent,
                'discount_amount': f"{discount_amount:,.2f}",
                'tax_percent': tax_percent,
                'tax_amount': f"{tax_amount:,.2f}",
                'grand_total': f"{grand_total:,.2f}"
            }

        elif form_type == 'proposal':
            active_tab = 'proposal'
            your_name = request.form.get('your_name', '')
            client_name = request.form.get('prop_client') or "Hiring Manager"
            project_title = request.form.get('project_title', '')
            skills = request.form.get('skills', '')
            delivery_days = request.form.get('delivery_days', '')
            budget = request.form.get('budget', '')
            tone = request.form.get('tone', 'professional')

            if tone == 'friendly':
                intro = f"Hi {client_name}! Hope you're having a great day. I just read your post about '{project_title}' and would love to jump in and help!"
                closing = "Let's hop on a quick chat whenever you're free—I'm excited to get started!"
            elif tone == 'persuasive':
                intro = f"Hello {client_name}, if you are looking for fast, reliable results for '{project_title}', you are in the right place."
                closing = "Message me now so we can lock in your timeline and start building immediately."
            else:
                intro = f"Dear {client_name},\n\nI carefully reviewed your requirements for '{project_title}' and am confident I can deliver an exceptional solution."
                closing = "Would you be available for a brief discussion today to finalize the scope and begin work?"

            proposal_text = (
                f"{intro}\n\n"
                f"With proven experience in {skills}, here is what I will deliver for you:\n"
                f"• End-to-end execution of {project_title}\n"
                f"• Clean, high-quality work with regular progress updates\n"
                f"• On-time delivery within {delivery_days} days\n"
                f"• Total Investment: {budget}\n\n"
                f"{closing}\n\n"
                f"Best regards,\n{your_name}"
            )

    return render_template('index.html', invoice=invoice_data, form_data=form_data, proposal=proposal_text,
                           active_tab=active_tab, reviews=data['reviews'],
                           page=page_key, seo=PAGES[page_key], latest_posts=get_posts()[:4])


@app.route('/', methods=['GET', 'POST'])
def home():
    return render_page('home')


@app.route('/invoice-generator', methods=['GET', 'POST'])
def invoice_page():
    return render_page('invoice')


@app.route('/proposal-writer', methods=['GET', 'POST'])
def proposal_page():
    return render_page('proposal')


# ---------- Blog ----------
@app.route('/blog')
def blog_index():
    seo = {'path': '/blog', 'title': 'Freelancer Blog: Invoicing, Proposals, Pricing & Payments | QuickLance',
           'description': 'Practical guides for freelancers: how to make invoices, write Upwork and Fiverr proposals, price your services and get paid on time.'}
    return render_template('blog_index.html', seo=seo, posts=get_posts())


@app.route('/blog/<slug>')
def blog_post(slug):
    posts = get_posts()
    post = next((p for p in posts if p['slug'] == slug), None)
    if not post:
        abort(404)
    related = [p for p in posts if p['slug'] != slug and p['category'] == post['category']]
    related += [p for p in posts if p['slug'] != slug and p not in related]
    seo = {'path': post['path'], 'title': f"{post['title']} | QuickLance", 'description': post['description']}
    return render_template('post.html', seo=seo, post=post, related=related[:3])


# ---------- Info / legal pages ----------
def _info(key):
    return render_template(f'pages/{key}.html', seo=INFO_PAGES[key], updated='18 December 2026')


@app.route('/about')
def about():
    return _info('about')


@app.route('/contact')
def contact():
    return _info('contact')


@app.route('/privacy-policy')
def privacy():
    return _info('privacy')


@app.route('/terms')
def terms():
    return _info('terms')


@app.route('/disclaimer')
def disclaimer():
    return _info('disclaimer')


# ---------- Crawlers ----------
@app.route('/sitemap.xml')
def sitemap():
    entries = [(f"{SITE}{p['path']}", LASTMOD) for p in PAGES.values()]
    entries.append((f"{SITE}/blog", get_posts()[0]['updated'] if get_posts() else LASTMOD))
    entries += [(f"{SITE}{p['path']}", p['updated']) for p in get_posts()]
    entries += [(f"{SITE}{p['path']}", LASTMOD) for p in INFO_PAGES.values()]
    urls = ''.join(f"  <url><loc>{loc}</loc><lastmod>{mod}</lastmod></url>\n" for loc, mod in entries)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    return Response(xml, mimetype='application/xml')


@app.route('/robots.txt')
def robots():
    return Response(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n', mimetype='text/plain')


@app.route('/ad-frame/<unit>')
def ad_frame(unit):
    """An ad for our partner site. It runs on this address, not theirs, so the ad script cannot read their page."""
    # Only inside a frame: opened directly, the ad script would run as this site.
    if unit not in AD_FRAME_UNITS or request.headers.get("Sec-Fetch-Dest") != "iframe":
        return abort(404)
    key, width, height = AD_FRAME_UNITS[unit]
    options = json.dumps({"key": key, "format": "iframe", "height": height, "width": width, "params": {}})
    return (f'<!DOCTYPE html><html><head><meta name="robots" content="noindex"></head><body style="margin:0;overflow:hidden">'
            f'<script>atOptions={options}</script><script data-cfasync="false" src="{AD_HOST}{key}" '
            f'onload="parent.postMessage(\'ad-ready\',\'{AD_PARTNER}\')"></script></body></html>', 200, {
        "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store",
        "Content-Security-Policy": f"frame-ancestors {AD_PARTNER}"})


@app.after_request
def opener_policy(resp):
    # a pop-up opened by an ad frame on this address must not be able to read our pages
    if request.endpoint != 'ad_frame':
        resp.headers.setdefault('Cross-Origin-Opener-Policy', 'same-origin')
    return resp


@app.route('/ads.txt')
def ads_txt():
    if not ADSENSE_CLIENT:
        abort(404)
    pub = ADSENSE_CLIENT.replace('ca-', '')
    return Response(f'google.com, {pub}, DIRECT, f08c47fec0942fa0\n', mimetype='text/plain')


@app.route('/google7f332598abb08dc8.html')
def google_verify():
    return send_from_directory(BASE_DIR, 'google7f332598abb08dc8.html')


@app.errorhandler(404)
def not_found(e):
    seo = {'path': request.path, 'title': 'Page not found | QuickLance', 'description': 'This page does not exist.'}
    return render_template('404.html', seo=seo, posts=get_posts()[:4]), 404


if __name__ == '__main__':
    app.run(debug=False)
