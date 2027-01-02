# QLab Advanced Scripts · GitHub Pages

Use Node 24 and pnpm 11 from the site directory.

```sh
pnpm install --frozen-lockfile
pnpm dev --host 127.0.0.1
```

Open [the local site](http://127.0.0.1:4321/Qlab-Scripts/). Run `pnpm build` to generate static HTML and check internal links, fragments and assets. Run `pnpm preview --host 127.0.0.1` to serve the build.

## Editing with Pages CMS

Open [Pages CMS](https://app.pagescms.org/github/antoniondc/Qlab-Scripts/master) with GitHub access to this repository. The Free plan is sufficient. The root .pages.yml maps the editable files. Saving to master under site/ triggers deployment. The changelog link opens CHANGELOG.md on GitHub directly. Keep CHANGELOG.txt as the historical record.

Edit English guides in src/docs/en and Portuguese guides in src/docs/pt using matching Markdown filenames. Contents.md feeds the side panel. The old English index URL redirects to the home page. Preserve links, anchors and code fences. Add images under public/images and use /Qlab-Scripts/images/ in links. Use lowercase names separated by hyphens, for example set-color.png. Check screenshots and metadata for private information. The build checks for unused media, duplicates and broken links. Keep script names exact in descriptions.json. Empty descriptions use the AppleScript metadata. The page layout and scripts remain in source control.

## Comparing upstream wiki edits

Run pnpm sync:wiki with Qlab-Scripts.wiki beside the repository or node tools/sync-wiki.mjs /path/to/wiki. Each run writes a new ignored .wiki-import/review-* folder. Compare its src/docs/en and public/images with the corresponding site folders. Merge individual changes and run pnpm build. Never replace the edited folders wholesale.

## Script library

The catalog reads the V4 and V5 AppleScript files at build time. Matching paths share one card. The newest supported major supplies the summary. Each version links to its own source, dependencies, permissions and release. Use `src/data/scripts.json` to map filenames to categories and shared guides. Run `python3 tools/shortcuts.py` after changing the Default templates. Template bindings can differ from a rehearsal workspace.

## Publish

Select GitHub Actions as the Pages source. Changes to site/, Scripts/V4/, Scripts/V5/ or .github/workflows/pages.yml on master publish site/dist automatically. Website Deployment also supports manual runs.
