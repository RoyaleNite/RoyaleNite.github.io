# royalenite.github.io

The portfolio of Waldre Roos, a software developer in Mbombela, South Africa: **[royalenite.github.io](https://royalenite.github.io)**.

Plain HTML, CSS and a little JavaScript, served by GitHub Pages with no build step on the server.

- `build.py` writes every page from the content at its top: `python3 build.py` (needs Pillow, to read picture sizes), then commit the HTML.
- `assets/site.css` and `assets/site.js` are the whole design and behaviour.
- Screenshots in `assets/img` are the real products showing their own demo data.
- Font: [Geist](https://github.com/vercel/geist-font), SIL Open Font License (`assets/fonts/OFL.txt`).
- `main` is the live site. Work on a branch and preview it before merging.

To preview locally: `npx serve .` and open the address it prints.
