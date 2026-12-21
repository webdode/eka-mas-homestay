# EKA MAS Home Stay – Website

Static HTML, bilingual (English default at `index.html`, Bahasa Indonesia at `id/index.html`) website for **EKA MAS Home Stay**, Jl. Ambarawati No.1, Banjar Kumbuh, Mas, Ubud, Gianyar, Bali 80571.
Data source: Google Maps listing https://maps.app.goo.gl/ufajRXA1WHa2SDmi8

No server or build tool is required to view or host — just plain HTML, CSS, JS, and optimized `.webp` images ready for GitHub Pages.

## Structure
```
index.html                         # English (canonical: https://www.ekamashomestay.com/)
id/index.html                      # Bahasa Indonesia (canonical: https://www.ekamashomestay.com/id/)
blog/index.html                    # English blog index
id/blog/index.html                 # Bahasa Indonesia blog index
blog/dewasite-web-design-bali/     # English article
id/blog/dewasite-web-design-bali/  # Bahasa Indonesia article
css/style.css                      # Stylesheet
js/main.js                         # Menu, scroll reveal, lightbox & non-www fallback
images/                            # All property photos & logo in optimized .webp format
CNAME                              # GitHub Pages canonical domain (www.ekamashomestay.com)
.htaccess                          # Apache/LiteSpeed 301 redirect (HTTP & non-www -> https://www.)
favicon.svg
site.webmanifest
404.html
sitemap.xml
robots.txt
.nojekyll                          # Tells GitHub Pages to serve plain HTML as-is
build.py                           # Helper script to regenerate all HTML, SEO & redirect files
```

## 1. Canonical Domain & SEO Consolidation (`https://www.ekamashomestay.com`)
All SEO signals are consolidated into one canonical host: **`https://www.ekamashomestay.com`**:
- `canonical`, `hreflang`, Open Graph (`og:url`, `og:image`), Twitter Card, JSON-LD Schema (`@id: https://www.ekamashomestay.com/#lodging`), `sitemap.xml`, and `robots.txt` all point exclusively to `https://www.ekamashomestay.com`.
- All internal navigation links use clean trailing-slash URLs (`/`, `/id/`, `/blog/`, `/id/blog/`) without `/index.html` duplication.
- `CNAME` (`www.ekamashomestay.com`) configures GitHub Pages to serve `www` as primary and automatically 301-redirect `ekamashomestay.com` → `https://www.ekamashomestay.com`.
- `.htaccess` enforces 301 redirects (`http://` and non-www `ekamashomestay.com` → `https://www.ekamashomestay.com`, plus stripping `/index.html`) on Apache/cPanel/LiteSpeed hosting.

## 2. DNS Setup (301 Redirect non-www → www)
### Option A: GitHub Pages
1. Push all files (including `CNAME`) to your repository root.
2. In your DNS registrar, add:
   - **CNAME** `www` → `<username>.github.io`
   - **A** `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
3. In GitHub **Settings → Pages**, verify Custom domain is `www.ekamashomestay.com` and enable **Enforce HTTPS**.

### Option B: Cloudflare DNS / Cloudflare Pages
1. Add both `www.ekamashomestay.com` (primary) and `ekamashomestay.com` in DNS/Pages.
2. Create a **Cloudflare Redirect Rule** (Rules → Redirect Rules):
   - When **Hostname equals** `ekamashomestay.com`
   - Static/Dynamic Redirect (`301`): `concat("https://www.ekamashomestay.com", http.request.uri.path)` (Preserve query string: ON).

## 3. Google Search Console
1. Verify `ekamashomestay.com` (Domain property) or `https://www.ekamashomestay.com` (URL prefix).
2. Submit sitemap: `https://www.ekamashomestay.com/sitemap.xml`.
3. Update the website URL on your Google Maps / Google Business Profile to `https://www.ekamashomestay.com/`.
