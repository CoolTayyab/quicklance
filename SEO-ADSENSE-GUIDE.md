# QuickLance: SEO, Traffic aur AdSense guide

## 1. Pehle ye upload karein (PythonAnywhere)

PythonAnywhere ke **Files** tab mein apni project folder (jahan `app.py` hai) mein ye files upload/replace karein:

```
app.py                      (replace)
templates/base.html         (new)
templates/index.html        (replace)
templates/blog_index.html   (new)
templates/post.html         (new)
templates/404.html          (new)
templates/pages/about.html, contact.html, privacy.html, terms.html, disclaimer.html   (new folder)
content/posts/*.html        (new folder, 17 articles)
static/style.css            (replace)
static/og-image.png         (new)
```

Phir **Web** tab mein:
1. **Reload** button dabayein.
2. **Force HTTPS** ko ON karein.
3. Check karein ke ye sab khulte hain: `/blog`, `/about`, `/privacy-policy`, `/sitemap.xml`.

Purana backup: `D:\freelancer-tool-backup-2026-12-18`

## 2. Google Search Console (on-page ke baad pehla kaam)

1. https://search.google.com/search-console kholein, apni property chunein (verification file pehle se lagi hui hai).
2. **Sitemaps** mein `sitemap.xml` submit karein.
3. **URL Inspection** mein har naya URL daal kar "Request indexing" karein, khaas taur par `/blog` aur 8 articles.
4. Har hafte **Performance** report dekhein: jo article impressions le raha hai magar clicks kam hain, uska title behtar karein.

## 3. AdSense

AdSense account (coolwolf1357) ne `quicklancestudio.pythonanywhere.com` ko site ke taur par add kar liya hai (19 Dec 2026). Publisher ID `ca-pub-9725598464878052` `app.py` mein lag chuki hai, jis se AdSense code har page par aur `/ads.txt` khud ban jate hain.

Phir bhi ye yaad rakhein: shared hosting ke subdomain par approval ki koi guarantee nahi, aur `ads.txt` root domain (pythonanywhere.com) par nahi lag sakti. Agar review mein reject ho to apna domain lena agla qadam hai (~$10/saal + PythonAnywhere paid plan).

### AdSense checklist

- [x] About, Contact, Privacy Policy (AdSense cookie wording ke saath), Terms, Disclaimer: ban chuke hain
- [x] Original, useful content: 17 articles (har ek 1,300-1,500 words) aur 2 tools
- [x] Saaf navigation, footer links, mobile friendly, 404 page
- [x] Misleading "Live Visitors" counter hata diya gaya hai
- [ ] **20 articles** tak le jayein (abhi 17 hain; neeche agent wala section dekhein). Approval ke liye ye sab se bara factor hai.
- [ ] Site ko 2-4 hafte Google mein index hone dein, kuch organic traffic aane dein, phir apply karein
- [x] AdSense mein site add ho gayi, publisher ID `app.py` mein lag gayi
- [ ] `app.py` upload karke AdSense mein Verify aur Request review
- [ ] AdSense mein **Privacy & messaging** ke andar GDPR consent message ON karein (EU/UK visitors ke liye zaroori)
- [ ] Reject ho to email mein reason parhein, theek karein aur 2 hafte baad dobara apply karein

**Jaldi approval ke liye ye kabhi na karein:** copy kiya hua ya spin kiya hua content, khareede hue backlinks ya traffic bots, apne ads par khud click karna. In se account hamesha ke liye ban ho sakta hai.

## 4. Naye articles: SEO agent

Project mein agent bana diya gaya hai: `.claude/agents/seo-blog-writer.md`. Wo `content/WRITING_GUIDE.md` ke rules follow karta hai. Ye rules original likhna, facts invent na karna aur internal links dena hain.

Istemal: Claude Code mein is folder ko khol kar likhein:

> seo-blog-writer agent se 3 naye articles likhwao

Article ki file `content/posts/` mein ban jayegi. Phir wo file PythonAnywhere par upload karke Reload karein. Wo blog aur sitemap mein khud aa jayegi, code change ki zaroorat nahi.

Agle articles ke liye topic ideas:
- How to write a cover letter for a freelance job
- Upwork profile overview examples
- How to create a quotation for a client

Rhythm: **har hafte 2-3 articles**. Ek sath 50 articles daalne se behtar hai ke regular naye articles aate rahein.

## 5. Off-page SEO aur backlinks (ye kaam aap ko khud karna hoga)

Main aap ki taraf se doosri websites par account nahi bana sakta na post kar sakta hoon. Ye aap khud karein. Sirf **asli, relevant** backlinks banayein. Spam directories aur khareede hue links nuksan dete hain.

**Pehle hafte (aasan, achhe links):**
1. **Apna Fiverr / Upwork / LinkedIn profile**: bio ya portfolio mein site ka link dein. Footer ka "Hire on Fiverr" link abhi `fiverr.com` par jata hai, use apne profile URL se badal dein.
2. **GitHub**: project ka public repo banayein, README mein site ka link dein.
3. **Product Hunt**, **AlternativeTo** ("free invoice generator" ke alternative ke taur par), **SaaSHub**, **There's An AI For That** jaisi tool directories par tool submit karein.
4. **Google Business Profile**: agar aap freelancing service bhi dete hain.

**Har hafte (traffic + links):**
5. **Quora / Reddit** (r/freelance, r/Upwork, r/Fiverr, r/pakistan): sawalon ke asli, mufeed jawab dein. Link sirf tab dein jab wo waqai jawab ka hissa ho. Har post mein link mat daalein, warna ban ho jayenge.
6. **Facebook groups** (Pakistani freelancer communities) aur **LinkedIn posts**: har article ka chhota summary post karein, link comments mein dein.
7. **Medium / LinkedIn Articles / Dev.to**: apne article ka chhota, alag likha hua version publish karein, end mein "full guide" ka link dein. Copy-paste na karein.
8. **Pinterest**: har article ke liye ek pin (Canva se image), link article par.
9. **YouTube Shorts / TikTok**: "invoice 60 second mein kaise banayein" jaisi screen recording, description mein link.

**Mahine mein 1-2 baar:**
10. **Guest posts**: freelancing aur career blogs ko email karke ek useful article offer karein, jis mein author bio mein link ho.
11. **HARO-type sites** (Qwoted, Featured.com): journalists ke freelancing ke sawalon ka jawab dein.

Ek simple spreadsheet rakhein: date, site, link URL, status.

## 6. Har mahine check karein

- Search Console: kaunse keywords par impressions aa rahe hain. Un par naya article ya puranay article mein naya section likhein.
- Puranay articles ko refresh karein aur `updated:` date badlein.
- `/sitemap.xml` khol kar dekhein ke saare articles maujood hain.
