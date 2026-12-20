I run a small free invoice generator for freelancers on Flask. People need a PDF of the invoice. That usually means installing WeasyPrint, wkhtmltopdf or ReportLab. Those are heavy, and on a free host such as PythonAnywhere they can be painful to set up.

So I skipped the PDF library completely. The browser already has a very good PDF engine: **Print → Save as PDF**. All you need is CSS that hides everything except the invoice when printing.

## 1. Render the invoice as normal HTML

The Flask route takes the form POST, calculates subtotal, discount and tax, and renders the result in the same template:

```python
@app.route('/invoice-generator', methods=['GET', 'POST'])
def invoice_page():
    return render_page('invoice')
```

The finished invoice sits in one wrapper:

```html
<div id="printable-invoice">
  ... client, items table, totals, payment details ...
</div>
<button type="button" onclick="window.print()" class="no-print">
  Download PDF / Print
</button>
```

## 2. The print stylesheet does the real work

```css
@media print {
  body { background: white; padding: 0; }
  body * { visibility: hidden; }
  #printable-invoice, #printable-invoice * { visibility: visible; }
  #printable-invoice {
    position: absolute; left: 0; top: 0;
    width: 100%; box-shadow: none;
  }
  .no-print { display: none !important; }
}
```

Why `visibility` and not `display: none`? With `display: none` on `body *` you would also hide the invoice's own parents, and nothing would print. `visibility: hidden` hides the nav, forms, ads and footer, but children can turn themselves back to `visible`. Then `position: absolute; top: 0` pulls the invoice to the top of the page, so there is no blank space where the hidden content was.

## 3. A logo without a server upload

Users can add a logo. Instead of storing files on the server, it is read with `FileReader` and kept in `localStorage`:

```js
reader.onload = function (e) {
  localStorage.setItem('quicklance_logo', e.target.result);
  applyLogo();
};
```

No storage, no privacy questions, and the logo is still there on the next visit.

## What you get

- No extra dependency or binary on the server
- The PDF looks exactly like the HTML (same fonts, same CSS)
- Selectable text in the PDF, not an image
- Works on mobile: Chrome and Safari both offer "Save as PDF"

**The trade-off:** the user has to pick "Save as PDF" in the print dialog, and you can't produce a PDF server-side (for example to email it). For a no-signup tool that is fine.

You can try the result here: [free invoice generator](https://quicklancestudio.pythonanywhere.com/invoice-generator). Questions about the approach are welcome in the comments.
