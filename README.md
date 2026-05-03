# Hotel Mahavir By Nana — Digital Menu

Pure Veg Family Restaurant • Since 1995

## Live menu

Once GitHub Pages is enabled (Settings → Pages → Source: **GitHub Actions**),
the menu is published at:

**https://s7jain.github.io/kk/**

The QR code in `assets/qr.svg` (and `assets/qr.png`) points to that URL and
is themed to match the restaurant's maroon-and-gold branding.

## Project layout

```
index.html          single-file responsive menu (HTML + CSS + JS)
assets/qr.svg       themed QR — vector, prints crisp at any size
assets/qr.png       themed QR — raster fallback (e.g. for WhatsApp)
scripts/make_qr.py  regenerates both QR files
.github/workflows/  auto-deploys to GitHub Pages on push
```

## Regenerating the QR

```bash
pip install 'qrcode[pil]'
python3 scripts/make_qr.py
```

Edit `URL` at the top of `make_qr.py` if the live URL changes.

## Updating menu items

All dishes, sections and prices live in the `MENU` array near the bottom of
`index.html`. Each entry is `[name, price, optional-tag]`.

## Contact

- 9168913315
- 9067641041
