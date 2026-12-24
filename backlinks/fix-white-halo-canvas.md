<!-- DEV draft (rb), 2026-12-24. posted, see log.md. Paste everything below this comment into the body.
Title: Fixing the white halo around cut-out images with canvas
Tags: javascript, webdev, canvas, tutorial -->

You remove a white background from an image, drop the PNG on a dark page, and there it is: a pale outline around everything. The mask is fine. The problem is the colour of the edge pixels, and you can fix most of it with one line of maths.

## Where the halo comes from

Edges in a photo or an antialiased logo aren't sharp. A pixel on the border is a mix of the subject and the background:

```
C = a * F + (1 - a) * B
```

`C` is the colour you see, `F` is the real subject colour, `B` is the background and `a` is how much of the pixel the subject covers.

A background remover works out `a` and writes it to the alpha channel. If it leaves the RGB values alone, the pixel still holds `C`, which has white mixed into it. On a white page you can't tell. On a dark page you see a light fringe.

## Solve for the real colour

You know `C`, `a` and `B` (white, so 255), so rearrange the formula:

```
F = (C - (1 - a) * B) / a
```

This is often called colour decontamination or defringing. In code:

```js
function removeHalo(imageData, bg = [255, 255, 255]) {
  const d = imageData.data;
  for (let i = 0; i < d.length; i += 4) {
    const a = d[i + 3] / 255;
    if (a === 0 || a === 1) continue; // only edge pixels need fixing
    for (let c = 0; c < 3; c++) {
      // Uint8ClampedArray rounds and clamps to 0-255 for us
      d[i + c] = (d[i + c] - (1 - a) * bg[c]) / a;
    }
  }
  return imageData;
}
```

And to use it:

```js
const ctx = canvas.getContext('2d', { willReadFrequently: true });
ctx.drawImage(img, 0, 0);
const data = ctx.getImageData(0, 0, canvas.width, canvas.height);
ctx.putImageData(removeHalo(data), 0, 0);
canvas.toBlob(blob => { /* save it */ }, 'image/png');
```

Take a pixel that is half covered by a pure red subject on white. It is stored as `(255, 128, 128)` with alpha 128. After the fix it is `(255, 2, 2)`, which is red again, give or take rounding.

## Very faint pixels are unreliable

Dividing by a small `a` magnifies every small error. Canvas adds to this, because browsers generally store pixels premultiplied by alpha, so faint pixels have already lost colour precision by the time you read them.

The practical answer is to drop the faintest pixels and stretch the rest:

```js
function tightenAlpha(imageData, low = 0.1, high = 0.95) {
  const d = imageData.data;
  for (let i = 3; i < d.length; i += 4) {
    const a = d[i] / 255;
    d[i] = Math.min(1, Math.max(0, (a - low) / (high - low))) * 255;
  }
  return imageData;
}
```

Run `removeHalo` first and `tightenAlpha` second. The colour fix needs the original alpha, because that is the value that describes how much white was mixed in. Treat 0.1 and 0.95 as starting points. Push `low` too far and hair turns into a hard-edged helmet.

## When this won't work

- **The background wasn't one flat colour.** `B` has to be known. For a grey studio backdrop, sample a pixel near the edge and pass that in. For a busy street, a single value is wrong almost everywhere.
- **The alpha is wrong.** If the mask includes a strip of background at full opacity, those pixels are skipped, since `a` is 1. Shrink the mask by a pixel first.
- **The tool already did it.** Some removers return corrected colours. Running this again makes the edges too dark, so compare before and after.
- **The image came from another origin.** `getImageData` throws a security error on a tainted canvas unless the image was loaded with CORS.

## Test on three backgrounds

White hides pale fringes and black hides dark ones, so neither is enough alone. Put the result on white, black and one loud colour:

```js
for (const bg of ['#fff', '#000', '#f0f']) {
  const el = new Image();
  el.src = url;
  el.style.background = bg;
  document.body.append(el);
}
```

If the edge looks clean on all three, you're done.

I run a small background remover that works in the browser. If you'd rather fix a fringe without code, I wrote up the steps here: [removing a white background from an image](https://removebgfromimagefree.blogspot.com/2026/12/remove-white-background-from-image.html).
