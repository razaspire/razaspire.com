# razaspire.com

Static website for Razaspire, an independent software studio.

- Pages are generated from `build.py` (one shared header/footer). Edit the copy there, run `python3 build.py`, commit.
- `assets/site.css` holds the design tokens and all styles. No build tooling, no JavaScript beyond the mobile menu.
- Deployed to Hostinger via Git deploy from `main`; `.htaccess` handles HTTPS and www redirects and the 404 page.
