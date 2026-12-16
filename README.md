# EKA MAS Home Stay – Website

Static HTML, bilingual (English default at `index.html`, Bahasa Indonesia at `id/index.html`) website for **EKA MAS Home Stay**, Jl. Ambarawati No.1, Banjar Kumbuh, Mas, Ubud, Gianyar, Bali 80571.
Data source: Google Maps listing https://maps.app.goo.gl/ufajRXA1WHa2SDmi8

No server or build tool is required to view or host — just plain HTML, CSS, JS, and optimized `.webp` images ready for GitHub Pages.

## Structure
```
index.html          # English (main page — double-click to open directly)
id/index.html       # Bahasa Indonesia
css/style.css       # Stylesheet
js/main.js          # Menu, scroll reveal & photo lightbox
images/             # All property photos & logo in optimized .webp format
favicon.svg
site.webmanifest
404.html
sitemap.xml
robots.txt
.nojekyll           # Tells GitHub Pages to serve plain HTML as-is
build.py            # Optional helper script to regenerate HTML/SEO if you edit copy in bulk
```

## 1. Open directly (without localhost)
Double-click `index.html` to open it straight in Safari/Chrome. All CSS, JS, WebP photos, lightbox, and the EN/ID language switch work directly without a local server.

## 2. Host on GitHub Pages
1. Create a new GitHub repository (e.g. `eka-mas-homestay`).
2. Upload all files inside this folder (`index.html`, `id/`, `css/`, `js/`, `images/`, `favicon.svg`, `site.webmanifest`, `404.html`, `sitemap.xml`, `robots.txt`, `.nojekyll`) to the root of the repository.
3. In GitHub, open **Settings → Pages**.
4. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then click **Save**.
5. Wait 1–2 minutes and your site will be live at `https://<username>.github.io/<repo-name>/` (or your custom domain).

## 3. Update domain for SEO (optional)
Before/after connecting your GitHub Pages URL or custom domain, replace `https://www.ekamashomestay.com` in `index.html`, `id/index.html`, `sitemap.xml`, and `robots.txt` (or change `SITE` in `build.py` and run `python3 build.py`).
