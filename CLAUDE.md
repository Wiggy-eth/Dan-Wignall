# Dan-Wignall

Dan Wignall's portfolio site, served by GitHub Pages from `main` at
https://wiggy-eth.github.io/Dan-Wignall/. The repo is public, so anything merged to `main` goes live.

## Where things go

- The pages are generated: edit `build.py`, then run `python3 build.py`. It writes `index.html` and one
  case-study page per project in `projects/<slug>/index.html`. Don't hand-edit the generated HTML.
- Projects are the `P` list in `build.py`. Each has a screenshot in `clips/` (JPEG, 960 x 600), or a
  figure panel when there's nothing public to show, plus links to a live page or real output.
- Experience, education and skills are the `CV` dict in `build.py`. Keep that section professional.
- Shared styles are in `assets/site.css`.
- Every project page links back to all work and to the previous and next project, which loop around.
  External links open in a new tab, so the portfolio stays open.
- Bigger files (drafts, full-size screenshots, previews for review) stay out of this repo.

## Rules

- Only real work and real jobs. Made-up sample projects were removed on purpose; don't add placeholders.
- Keep the design plain: real screenshots, no generated artwork or decorative AI-style graphics.
- Keep the phone number and the résumé PDF off the site. The email address is the only contact shown.
- Class study pages and real trading results stay off until Dan says otherwise.
- Changes go through pull requests. To check a change, serve the folder (`python3 -m http.server`) and screenshot it
  at desktop and phone widths before opening the PR.
