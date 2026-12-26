# Oak 使用手册 · Oak User Guide

[中文手册](https://oakvideoeditorcommunity.github.io/oak-docs/) · [English guide](https://oakvideoeditorcommunity.github.io/oak-docs/en/)

Edit the Chinese chapters in `manual/` and the matching English chapters in `manual/en/`.
Keep both locales in sync in `manual/.vitepress/contents.mts`. Screenshots and sample subtitles live in `manual/public/`.

## 本地预览 · Local preview

```sh
cd manual
npm ci
npm run dev
```

## 发布 · Publishing

Pushes to main and manual runs of the Pages workflow publish VitePress to GitHub Pages.
To test the project path locally, run these commands from `manual/`.

```sh
PAGES_BASE=/oak-docs/ npm run build
npm run preview
```

The original Sphinx sources at the repository root and in `zh/` remain available for historical reference.
