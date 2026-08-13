# zengzhangheike.com

范冰《增长黑客》官方站 —— 作者本人开源，全文免费阅读。

- 风格：深色极客工具风（红黑，与纸质书封面同色），复刻自 [fde4.ai](https://fde4.ai)
- 技术：VitePress 1.x + GitHub Pages + GitHub Actions
- 书稿真源：[xdash/zengzhangheike-the-book](https://github.com/xdash/zengzhangheike-the-book)（CI 构建时同步，本地改动请先 `npm run sync:book`）

## 常用命令

```bash
npm install            # 安装（postinstall 自动打 Inter 子集字体补丁）
npm run sync:book      # 从本地 ../zengzhangheike-the-book 同步章节
npm run docs:dev       # 本地开发（改稿期用 dev，不要用 preview）
npm run docs:build     # 构建到 docs/.vitepress/dist
```

## 运维红线

- `socialLinks` 只准内联 SVG（字符串图标会运行时请求 api.iconify.design，墙外）
- 书稿正文里的裸 HTML 标签（如 `<activity>`）由 `scripts/sync_book.py` 在 fenced code 块外统一转义，勿手工改 `docs/book/`（构建产物，gitignored）
- 改稿期用 `docs:dev`；`preview` 会把 dist 清单缓存进内存，重新构建后必须重启进程
