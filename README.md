# kova-social

Public image hosting for Kova Health's Instagram and Facebook posts (scheduled through Buffer).

- `specs/*.json` describe each image (headline, body, theme). Pushing a spec triggers the **Render images** workflow, which draws the PNG in Kova's house style and commits it to `img/`.
- Public link for any image: `https://raw.githubusercontent.com/DocketMinds/kova-social/main/img/<name>.png`
- `render.py` is the renderer; `fonts.py` downloads the Bricolage Grotesque font at build time; `brand/` holds the Kova wordmark.

Only public social content belongs here.
