import DefaultTheme from 'vitepress/theme'
import { h } from 'vue'
import './custom.css'
import GeekHome from './GeekHome.vue'
import BackToBookIndex from './BackToBookIndex.vue'
import LangMemory from './LangMemory.vue'
import NotFound from './NotFound.vue'

export default {
  extends: DefaultTheme,
  Layout() {
    return h(DefaultTheme.Layout, null, {
      // book/ 章节页底部注入「返回本书目录」（doc-bottom slot，不触碰同步的书稿）
      'doc-bottom': () => h(BackToBookIndex),
      // 语言状态记忆（挂载于全站）
      'layout-top': () => h(LangMemory),
      // 双语 404（书正文仅中文的兜底出口）
      'not-found': () => h(NotFound),
    })
  },
  enhanceApp({ app }) {
    app.component('GeekHome', GeekHome)
  },
}
