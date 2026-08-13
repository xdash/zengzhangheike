import { defineConfig } from 'vitepress'
import bookSidebar from './book-sidebar.json'

const BOOK_REPO = 'https://github.com/xdash/zengzhangheike-the-book'

export default defineConfig({
  title: 'ZENGZHANGHEIKE.COM',
  description: '范冰《增长黑客》官方站 · 作者本人开源，全文免费阅读 | Growth Hacker by Fan Bing, free to read',
  lang: 'zh-CN',
  cleanUrls: true,
  appearance: 'force-dark',
  head: [
    ['link', { rel: 'icon', type: 'image/jpeg', href: '/cover.jpeg' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:site_name', content: 'zengzhangheike.com' }],
    ['meta', { property: 'og:title', content: '《增长黑客》范冰 著 · 作者开源，全文免费' }],
    ['meta', { property: 'og:description', content: '国内最早系统阐述增长黑客方法论的著作。2015 年电子工业出版社出版，十年之后作者本人把全文免费放到了阳光下。' }],
    ['meta', { property: 'og:image', content: 'https://zengzhangheike.com/cover.jpeg' }],
    ['meta', { property: 'og:url', content: 'https://zengzhangheike.com/' }],
  ],
  themeConfig: {
    nav: [
      { text: '首页', link: '/' },
      { text: '在线阅读', link: '/book/' },
      { text: '推荐语', link: '/#endorse' },
      { text: '作者', link: '/#author' },
    ],
    sidebar: {
      '/book/': bookSidebar,
    },
    socialLinks: [
      // 内联 SVG 图标：默认字符串图标会在运行时回退请求 api.iconify.design（墙外地址），禁用
      { icon: { svg: '<svg role="img" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg"><title>GitHub</title><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>' }, link: BOOK_REPO },
    ],
    footer: {
      message: 'Full text open-sourced by the author on GitHub',
      copyright: '© 2026 zengzhangheike.com',
    },
  },
  locales: {
    root: {
      label: '中文',
      lang: 'zh-CN',
    },
    en: {
      label: 'English',
      lang: 'en-US',
      link: '/en/',
      themeConfig: {
        nav: [
          { text: 'Home', link: '/en/' },
          { text: 'Read Online', link: '/book/' },
          { text: 'Endorsements', link: '/en/#endorse' },
          { text: 'Author', link: '/en/#author' },
        ],
      },
    },
  },
})
