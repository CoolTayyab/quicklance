# Writing guide: Blogger tool blogs (coolwolf1357)

There are two Blogger blogs. Both are waiting for Google AdSense approval, so every post must be original, genuinely useful and well formatted.

## The blogs and their tools

### A. Remove BG From Image Free: https://removebgfromimagefree.blogspot.com
- Tool page: https://removebgfromimagefree.blogspot.com/p/remove-background-from-image-free-no.html
- What the tool does (do not claim more than this): you upload an image, and an AI model runs **in your browser** to remove the background, so the image is not uploaded to a server. You can keep a transparent background or fill it with a colour, including a custom colour picker. Sliders adjust the edge cut-off and the edge softness. A "trim" option crops away empty transparent space. You then download the result as a PNG. It works best on clear subjects such as people, products and logos. Results on hair, glass or busy backgrounds may need touch-ups.
- Existing posts (link to them where relevant):
  - https://removebgfromimagefree.blogspot.com/2026/12/how-to-remove-background-from-image.html
  - https://removebgfromimagefree.blogspot.com/2026/12/how-to-make-transparent-background.html
  - https://removebgfromimagefree.blogspot.com/2026/12/remove-white-background-from-image.html

### B. Image Compressor Hub Pro: https://imagecompressorhubspro.blogspot.com
- Tools page: https://imagecompressorhubspro.blogspot.com/p/full-tools-page-header-intro-3-tools.html
- Tool features (do not claim more than this):
  1. **Image compressor:** accepts JPG/JPEG, PNG, WEBP and GIF. A quality slider goes from 10% to 100% (default 70%). You download the compressed image. Processing happens in the browser and nothing is uploaded. There is no exact "target KB" box: you lower the quality until the size fits.
  2. **QR code generator:** you enter any text or URL, generate the code and download it.
  3. **Unit converter:** length, weight and temperature.
- Existing posts:
  - https://imagecompressorhubspro.blogspot.com/2026/12/reduce-image-file-size-without-losing-quality.html
  - https://imagecompressorhubspro.blogspot.com/ (also has a post "How to Compress an Image to 100KB Online for Free")

## Output file format

Save each post as `D:\freelancer-tool\blogger\<blog>\<slug>.html`, where `<blog>` is `removebg` or `imagecompressor`. The file has a header, then a line with only `---`, then the HTML body:

```
title: How to Change Photo Background Color Online (Free)
labels: Background Remover, Photo Editing
description: 140-150 characters for Blogger's "Search description" field.
---
<p>...</p>
<h2>...</h2>
```

- Body HTML may only use `<p> <h2> <h3> <ul> <ol> <li> <strong> <em> <a> <blockquote> <table> <thead> <tbody> <tr> <th> <td>`. **Never use Markdown** (`#`, `**`, `[text](url)`). That mistake is what broke the old posts. No `<h1>` (Blogger adds the title), no images, scripts or inline styles.
- Links: full https URLs. Link 1-2 times to the blog's tool page, and 2-3 times to other posts on the same blog. Never link between the two blogs.

## Quality rules

- 1,000 to 1,400 words. Give the answer in the first 2-3 sentences. Use 4-7 `<h2>` sections.
- Give concrete help: numbered step-by-step instructions using the actual tool controls, real situations (online job and exam forms, WhatsApp, Daraz or Amazon-style product photos, CVs, passports), troubleshooting and tips. Add a table where it helps.
- End with `<h2>Frequently asked questions</h2>` and 3-4 questions, each an `<h3>` followed by a `<p>`.
- Use plain, friendly English with short sentences.
- **Honesty:** never invent statistics, studies or official rules. If a form, marketplace or government site has size or photo rules, say that rules differ and the reader should check that site's official instructions. Example numbers must be labelled as examples. Do not promise "no quality loss" or "perfect results".
- Avoid filler such as "In today's digital world". Do not repeat the same point in different words.
