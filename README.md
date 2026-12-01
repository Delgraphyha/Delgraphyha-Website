# Delgraphyha-Website

Static, no-build-step website for Delgraphyha and Wanderovlog, deployed via Cloudflare Pages (branch `main` = live, `draft` = preview) with Git-integration auto-deploy.

Structure: one folder per language (`fa/`, `de/`, `en/`) with matching pages (`index`, `music`, `stories`, `order`, `shorts-factory`, `privacy`, `terms`, `contact`), shared styling in `assets/site.css`, and a strict `_headers` Content-Security-Policy (no inline `<style>`, no third-party embeds/iframes).

See `RESUME.md` for current status and the running work log — read it, and add to it, before changing anything here.
