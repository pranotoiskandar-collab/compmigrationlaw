# Field staff handbook (Buku saku pendamping lapangan)

Source of the A5 PDFs in `site/materials/files/` (`imr-buku-saku-pendamping-lapangan.pdf`, `imr-field-staff-handbook.pdf`)
and the web pages `site/field-guide/` (EN) and `site/field-guide/id/` (ID).

- Text: `content_id.html` (Indonesian, written first) and `content_en.html`.
- Screenshots: `shots/` (phone size, taken from a local build of the site with `shots.js`, which needs the built site served on localhost:8765).
- Fonts come from `site/assets/fonts/` and the cover image from `site/images/borobudur/ship-relief-1899.jpg` (Rijksmuseum, CC0).

Rebuild:

    python3 build/field-guide/build.py /tmp/fg site/field-guide
    node build/field-guide/render.js /tmp/fg               # needs playwright; writes the two PDFs
    cp /tmp/fg/imr-*.pdf site/materials/files/

Figures in the text are phrased "more than N" so they stay true as the databases grow.
