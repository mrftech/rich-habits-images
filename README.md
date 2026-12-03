# rich-habits-images

Post images for the Rich Habits Facebook page, rendered automatically by GitHub Actions.

- `code/` the locked drawing system (shapes to scale, object charts, hand-drawn metaphors, visual puns, cartoons) and the gate-1 QA checker.
- `specs/<id>.json` one small recipe per post: `{"id", "module", "fn", "opts"}`.
- `out/<id>.png` the finished image, plus `out/<id>.qa.json` with the QA report.
- `.github/workflows/render.yml` renders every new or changed recipe on push and commits the images back.

Images are public so ContentStudio can import them by URL:
`https://raw.githubusercontent.com/mrftech/rich-habits-images/main/out/<id>.png`

Rules and approved references: the "Rich Habits visual reference" page and the growth playbook.
