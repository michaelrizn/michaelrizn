# Mikhail Ryazanov — website

Owner-selected hosting: GitHub Pages. Intended repository: michaelrizn/michaelrizn (not created by this build). Local preparation does not imply publication.

## Build and preview

Run `python3 -B website/developer/build.py` from the project root.
Serve `website/developer/dist` with a local static server.

The public export contains only static pages and assets; no dependencies, analytics, external fonts, forms or runtime JavaScript.

## Pages

- /
- /apps/viceorama/
- /apps/viceorama/support/
- /apps/viceorama/privacy/
- /privacy/
- /404.html

## Add an app

Add an app entry to content.json, put its icon in assets/<slug>.png, write its real description, FAQ and privacy sections, then rebuild. Existing app paths stay stable. Do not copy one app's policy to another without checking its data practices.

## GitHub Pages

After approving the local result, publish the contents of dist/ to docs/ in the selected repository; keep the small site builder under site/. Keep the application repository and private review contacts outside it. Configure Pages: main branch, /docs, HTTPS. .nojekyll bypasses Jekyll. Verify actual public home/support/privacy URLs without login before adding them to App Store Connect.

The site marks Viceorama In development and has no download button until the App Store listing is live. Update the app's status, FAQ and real download URL together after release.

Sources checked: GitHub Pages documentation for free public repository hosting and publishing, plus its IP logging notice. The selected repository is public; publication is verified separately.

Base path is /michaelrizn for the selected project repository. Update basePath in content.json if the repository or custom domain changes. Theme: warm graphite.
