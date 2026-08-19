<script setup>
// zengzhangheike.com 首页 · 深色极客工具风（红黑版，与纸质书封面同色）
// 文案真源：书 repo README / 推荐序 / 推荐语（xdash/zengzhangheike-the-book）
import { ref, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  lang: { type: String, default: 'zh' },
})

const BOOK_REPO = 'https://github.com/xdash/zengzhangheike-the-book'
const EPUB_URL = 'https://github.com/xdash/zengzhangheike-the-book/raw/main/%E5%A2%9E%E9%95%BF%E9%BB%91%E5%AE%A2-%E8%8C%83%E5%86%B0.epub'

// 固底条：滑过第一屏后逐渐出现
const showDock = ref(false)
const onScroll = () => {
  showDock.value = window.scrollY > window.innerHeight * 0.8
}
const toTop = () => window.scrollTo({ top: 0, behavior: 'smooth' })

onMounted(() => {
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onUnmounted(() => {
  window.removeEventListener('scroll', onScroll)
})

const copy = {
  zh: {
    badge: '作者本人开源 · 全文免费 · 保留原书全部插图',
    titleDim: '增长黑客',
    titleEm: 'GROWTH HACKER',
    heroSub: '创业公司的用户与收入增长秘籍',
    authorLine: '范冰 著 · 电子工业出版社',
    tagMono: 'GROWTH HACKER · SECRETS OF USER & REVENUE GROWTH FOR STARTUPS',
    tagPre: '国内最早系统阐述「增长黑客」方法论的著作：以数据驱动营销、以市场指导产品、用技术手段贯彻增长目标，',
    tagShimmer: '用低成本实现用户与收入的爆发式增长',
    tagPost: '。如今，作者本人把全文免费放到了阳光下。',
    ctaGh: 'GitHub 仓库 ↗',
    ctaRead: '免费在线阅读 →',
    ctaEpub: '下载 EPUB ↗',
    info: [['全文免费 · 作者授权开源', ''], ['保留原书', '全部插图'], ['经典之作 · ', '方法论今天仍成立']],
    aboutEyebrow: 'THE BOOK · 关于本书',
    aboutTitle: '一本被作者亲手开源的经典',
    aboutLead: '本书是国内最早系统介绍「增长黑客」的著作。书中的许多案例已经带上了时代的印记，但其底层的方法论——用数据说话、用实验验证、用产品本身驱动增长——在今天依然成立，甚至被越来越多的团队奉为常识。',
    aboutQuote: '与其让它躺在书架上积灰，不如把它放到阳光下。我把全书内容免费公开，希望它能继续帮到正在创业路上摸索的人、对增长感兴趣的产品和运营同学，以及任何想把「增长」这件事想得更清楚一点的读者。',
    aboutQuoteBy: '—— 范冰，写在开源时',
    facts: [
      ['书名', '《增长黑客：创业公司的用户与收入增长秘籍》'],
      ['作者', '范冰（网名 XDash）'],
      ['出版', '电子工业出版社'],
      ['ISBN', '978-7-121-26360-6'],
      ['推荐序', 'Timothy C. Draper（「病毒营销」缔造者）'],
      ['获取', '本站全文免费 · GitHub 开源 · EPUB 离线'],
    ],
    whyEyebrow: 'WHAT IS GROWTH HACKING · 概念',
    whyTitle: '增长黑客：用代码和创意取代广告预算的人',
    whyLead1: '「增长黑客」（Growth Hacker）起源于硅谷：一群以数据驱动营销、以市场指导产品、通过技术手段贯彻增长目标的人。他们既懂技术，又懂用户心理，擅长用低成本甚至零成本的手段，为初创公司带来用户与收入的爆发式增长。',
    whyLead2: '靠砸钱买流量的时代已经过去。这本书回答的问题是：预算为零时，增长从哪里来？答案是产品本身、数据实验，和那些被大公司忽视的小杠杆。',
    whyStats: [
      { num: '8', unit: '章', lbl: '从 PMF 到病毒传播的完整闭环' },
      { num: '5', unit: '个', lbl: '中外公司完整案例复盘' },
      { num: 'Draper', unit: '作序', lbl: '「病毒营销」缔造者亲笔推荐序' },
      { num: '¥0', unit: '', lbl: '作者本人开源 · 全文免费' },
    ],
    bookEyebrow: 'CONTENTS · 全书目录',
    bookTitle: '八章，走完增长的完整闭环',
    bookLead: '以 AARRR 漏斗为骨架：从创造正确的产品开始，获取用户、激发活跃、提高留存、增加收入、病毒传播，最后以五个完整案例收束。',
    chapters: [
      ['01', '增长黑客的崛起', '/book/03-第1章-增长黑客的崛起'],
      ['02', '创造正确的产品', '/book/04-第2章-创造正确的产品'],
      ['03', '获取用户', '/book/05-第3章-获取用户'],
      ['04', '激发活跃', '/book/06-第4章-激发活跃'],
      ['05', '提高留存', '/book/07-第5章-提高留存'],
      ['06', '增加收入', '/book/08-第6章-增加收入'],
      ['07', '病毒传播', '/book/09-第7章-病毒传播'],
      ['08', '完整案例集', '/book/10-第8章-完整案例集'],
    ],
    outroParts: [
      ['text', '另有 '], ['link', '推荐序（Tim Draper）', '/book/00-推荐序'], ['text', '、'],
      ['link', '自序', '/book/01-自序'], ['text', '、'],
      ['link', '推荐语', '/book/02-推荐语'], ['text', '、'],
      ['link', '后记《增长黑客的职业道德》', '/book/11-后记-增长黑客的职业道德'], ['text', '，与两份附录：'],
      ['link', 'A · 常用指标清单', '/book/12-附录A-增长黑客应当关注的常用指标'], ['text', ' / '],
      ['link', 'B · 国外优秀增长黑客名单', '/book/13-附录B-国外优秀增长黑客名单'],
    ],
    bookCta: '免费在线阅读 →',
    casesEyebrow: 'CASE FILES · 完整案例集',
    casesTitle: '真实公司的增长实战复盘',
    casesLead: '第 8 章的五个完整案例，加上贯穿全书的大小实例——看别人的战役，想自己的战场。',
    cases: [
      { idx: '01 / AIRBNB', h: 'Airbnb', p: '从靠卖麦片续命到短租帝国：借 Craigslist 挖掘新用户、用专业摄影提升转化，增长史上的教科书战役' },
      { idx: '02 / TINDER', h: 'Tinder', p: '「得女性者得天下」：校园地推点燃社交裂变，配合聪明的产品机制设计，把约会应用送进一代年轻人的手机' },
      { idx: '03 / GITHUB', h: 'GitHub', p: '解决自己的实际问题起家，靠网络效应积聚人气、以免费带动收费，长成代码托管的代名词' },
      { idx: '04 / 美丽说', h: '美丽说', p: '500 元撬动第一批种子用户：导购社区的社交红利获取、内容运营与「更聪明的分享链接」' },
      { idx: '05 / 外卖库', h: '外卖库', p: '大学生创业团队的低成本获客实录：没有预算时，执行力本身就是增长引擎' },
      { idx: '06 / INSTAGRAM', h: 'Instagram', p: '创造正确的产品：从功能臃肿的 Burbn 砍掉九成，只留照片、滤镜与分享，完成重生' },
    ],
    endorseEyebrow: 'ENDORSEMENTS · 各界推荐',
    endorseTitle: '他们为这本书背书',
    endorseMore: '完整推荐语收录于书中，',
    endorseMoreLink: '点此阅读',
    quotes: [
      { q: '互联网最有趣的地方在于，永远存在一种可能，让你可以零成本获得巨大的用户。……很高兴中国终于有了这样一本研究增长黑客的书，尤其是大量的本土案例，这是国外书中无法获得的宝贵财富。', name: '陈大年', title: '盛大网络、连尚网络（WiFi 万能钥匙）创始人' },
      { q: '站在今天这个时间节点上，当我评估一家公司的商业蓝图时，『是否懂得运用黑客增长术』会与『如何研发产品服务』视作同等重要。', name: 'Timothy C. Draper', title: '硅谷传奇风险投资家 · 「病毒营销」缔造者 · 本书推荐序作者' },
      { q: '创业很多时候需要的是「四两拨千斤」的智慧，如何用巧妙的方法最高效地获得最多的资源和用户——这就是增长黑客的智慧。', name: '刘成城', title: '36 氪 CEO' },
      { q: '靠砸钱简单粗暴地买流量的时代已经过去了，这等事是个人都可以干。而牛掰的团队会用最少的钱赚取最多的眼球和流量。', name: '金凤春', title: '赛富投资基金合伙人' },
      { q: '每个创业团队都要面对「增长」的挑战，期待这本书让你了解并掌握黑客增长术的方法与技巧，不再束手无策。', name: '冯大辉', title: '丁香园 CTO' },
      { q: '黑客增长术基本是硅谷互联网公司必备的基础能力，但国内这块还刚起步，而系统性的操作方式更少，希望范冰的这本书能给大家带来一些启示。', name: '王华东', title: '经纬创投合伙人' },
    ],
    fitYes: '适合谁读',
    fitYesList: [
      '正在创业、为用户与收入增长发愁的创始人',
      '产品、运营、市场岗位上的一线从业者',
      '想入行增长相关岗位的在校生与新人',
      '对互联网经典增长案例感兴趣的研究者',
    ],
    fitNo: '不适合谁 · 先说清楚',
    fitNoList: [
      '期待「读完就暴涨」的万能银弹的人——书里有方法与案例，没有魔法',
      '只想找最新平台流量玩法的人——请把本书当地基读，不当时讯读',
    ],
    authorTag: '作者 · THE AUTHOR',
    authorName: '范冰（XDash）',
    authorLines: [
      '「增长黑客」概念在国内的早期引介者和实践者',
      'ZengZhang.AI 主理人，10 年+ 营销咨询顾问经验，AI 前沿玩家',
      '服务过东风汽车、华为荣耀、金融机构、直播 MCN 等企业客户',
      '另著有开源书《前线部署工程师》（fde4.ai）',
    ],
    faqEyebrow: 'FAQ · 你可能想问',
    faqs: [
      ['这本书真的全文免费吗？', '是。作者本人将全书开源于 GitHub，本站与仓库同步更新，保留原书全部插图；也可以下载 EPUB，导入任意阅读器离线阅读。'],
      ['这本书今天读会不会过时？', '案例有时代印记，方法论不过时：PMF、MVP、A/B 测试、AARRR 漏斗、病毒循环——这些今天已是增长团队的日常语言。把本书当地基读，不当新闻读。'],
      ['纸质书还能买到吗？', '本书由电子工业出版社出版，各大电商与二手书平台搜索「增长黑客 范冰」即可。注意与肖恩·埃利斯的同名译作区分——认准作者范冰。'],
      ['可以转载或分享吗？', '欢迎免费阅读与非商业性分享，转载请务必注明出处与作者；任何商业用途（出版、培训、付费内容改编等）须事先获得作者书面许可。'],
      ['发现错漏怎么办？', '到 GitHub 仓库提 Issue 或 PR，本站随仓库同步更新。'],
    ],
    closingEyebrow: 'WHY FREE · 写在最后',
    closingTitle: '知识的价值在于流动，而不在于囤积',
    closingLead: '作者选择把全书免费公开——如果它曾帮你把「增长」想得更清楚一点，欢迎 Star GitHub 仓库，或把它分享给需要的人。',
    closingGh: 'GitHub Star 支持 ↗',
    finalCta: '免费在线阅读 →',
    finalRisk: '全文免费 · 无需注册 · 保留原书全部插图',
    footBrand: '《增长黑客》· 范冰 著 · 电子工业出版社',
    footGh: 'GitHub 开源仓库',
    footNote: '免费阅读与分享，转载请注明出处',
    footLinks: '友情链接',
    dockTop: '返回顶部 ↑',
    dockCta: '免费阅读 →',
  },
  en: {
    badge: 'Open-sourced by the author · Free full text · All original illustrations',
    titleDim: '增长黑客',
    titleEm: 'GROWTH HACKER',
    heroSub: 'Secrets of User & Revenue Growth for Startups',
    authorLine: 'by Fan Bing · Broadview Publishing',
    tagMono: '增长黑客：创业公司的用户与收入增长秘籍',
    tagPre: 'The first systematic book on Growth Hacking published in China: data-driven marketing, market-guided products, and technical means to ',
    tagShimmer: 'achieve explosive user and revenue growth at near-zero cost',
    tagPost: '. Now the author has open-sourced the full text himself.',
    ctaGh: 'GitHub Repo ↗',
    ctaRead: 'Read Free Online →',
    ctaEpub: 'Download EPUB ↗',
    info: [['Free full text · open-sourced by the author', ''], ['All ', 'original illustrations'], ['A classic · ', 'the methodology still holds']],
    aboutEyebrow: 'THE BOOK · ABOUT',
    aboutTitle: 'A classic, open-sourced by its own author',
    aboutLead: 'This was among the first books to systematically introduce Growth Hacking to China. Some cases carry the marks of their era — but the underlying methodology, let data speak, validate by experiment, and let the product itself drive growth, has only become more mainstream.',
    aboutQuote: 'Rather than letting it gather dust on a shelf, I chose to put it in the sunlight — so it can keep helping founders on their journey, product and operations folks curious about growth, and anyone who wants to think more clearly about growth itself.',
    aboutQuoteBy: '— Fan Bing, on open-sourcing the book',
    facts: [
      ['Title', 'Growth Hacker: Secrets of User & Revenue Growth for Startups'],
      ['Author', 'Fan Bing (a.k.a. XDash)'],
      ['Publisher', 'Broadview Publishing'],
      ['ISBN', '978-7-121-26360-6'],
      ['Foreword', 'Timothy C. Draper (coined "viral marketing")'],
      ['Access', 'Free here · open on GitHub · EPUB download'],
    ],
    whyEyebrow: 'WHAT IS GROWTH HACKING · THE CONCEPT',
    whyTitle: 'Growth hackers: people who replace ad budgets with code and creativity',
    whyLead1: 'Growth Hacking originated in Silicon Valley: people who drive marketing with data, guide products with market signals, and execute growth goals through technical means. They know both technology and user psychology, and excel at creating explosive growth for startups at low or even zero cost.',
    whyLead2: 'The era of buying traffic with brute-force budgets is over. This book answers one question: with zero budget, where does growth come from? From the product itself, from data experiments, and from the small levers big companies overlook.',
    whyStats: [
      { num: '8', unit: 'ch.', lbl: 'A complete loop from PMF to viral loops' },
      { num: '5', unit: '', lbl: 'Full case studies, China and abroad' },
      { num: 'Draper', unit: '', lbl: 'Foreword by the father of viral marketing' },
      { num: '¥0', unit: '', lbl: 'Open-sourced by the author · free forever' },
    ],
    bookEyebrow: 'CONTENTS · TABLE OF CHAPTERS',
    bookTitle: 'Eight chapters. The complete growth loop.',
    bookLead: 'Structured along the AARRR funnel: start by building the right product, then acquisition, activation, retention, revenue, and virality — closing with five complete case studies. (The full text is in Chinese.)',
    chapters: [
      ['01', 'The Rise of Growth Hackers', '/book/03-第1章-增长黑客的崛起'],
      ['02', 'Building the Right Product', '/book/04-第2章-创造正确的产品'],
      ['03', 'Acquiring Users', '/book/05-第3章-获取用户'],
      ['04', 'Driving Activation', '/book/06-第4章-激发活跃'],
      ['05', 'Improving Retention', '/book/07-第5章-提高留存'],
      ['06', 'Growing Revenue', '/book/08-第6章-增加收入'],
      ['07', 'Viral Loops', '/book/09-第7章-病毒传播'],
      ['08', 'The Complete Case Files', '/book/10-第8章-完整案例集'],
    ],
    outroParts: [
      ['text', 'Plus: '], ['link', 'Foreword (Tim Draper)', '/book/00-推荐序'], ['text', ' · '],
      ['link', "Author's Preface", '/book/01-自序'], ['text', ' · '],
      ['link', 'Endorsements', '/book/02-推荐语'], ['text', ' · '],
      ['link', 'Afterword: The Ethics of Growth Hacking', '/book/11-后记-增长黑客的职业道德'], ['text', ' · Appendices: '],
      ['link', 'A · Key Metrics', '/book/12-附录A-增长黑客应当关注的常用指标'], ['text', ' / '],
      ['link', 'B · Notable Growth Hackers', '/book/13-附录B-国外优秀增长黑客名单'],
    ],
    bookCta: 'Read Free Online →',
    casesEyebrow: 'CASE FILES · THE COMPLETE CASES',
    casesTitle: 'Real companies. Real growth battles.',
    casesLead: 'Five complete teardowns in Chapter 8, plus dozens of examples throughout — study their battles to win your own.',
    cases: [
      { idx: '01 / AIRBNB', h: 'Airbnb', p: 'From selling cereal to stay alive to a short-stay empire: piggybacking Craigslist for users and boosting conversion with professional photography' },
      { idx: '02 / TINDER', h: 'Tinder', p: '"Win the women, win the market": campus seeding ignited social virality, paired with clever product mechanics' },
      { idx: '03 / GITHUB', h: 'GitHub', p: 'Built to scratch its own itch, grown by network effects and a free-to-paid engine into the synonym of code hosting' },
      { idx: '04 / MEILISHUO', h: 'Meilishuo', p: 'First seed users for ¥500: social-dividend acquisition and content operations of a shopping-guide community' },
      { idx: '05 / WAIMAIKU', h: 'Waimaiku', p: 'A college startup\'s low-cost acquisition playbook: with no budget, execution itself is the growth engine' },
      { idx: '06 / INSTAGRAM', h: 'Instagram', p: 'Build the right product: cutting 90% of the bloated Burbn to keep only photos, filters, and sharing' },
    ],
    endorseEyebrow: 'ENDORSEMENTS · PRAISE',
    endorseTitle: 'Endorsed by founders and investors',
    endorseMore: 'The full endorsements are in the book — ',
    endorseMoreLink: 'read them here',
    quotes: [
      { q: 'The most fascinating thing about the internet is the ever-present possibility of acquiring massive users at zero cost. I\'m glad China finally has a book on growth hacking — its wealth of local cases is a treasure no foreign book can offer.', name: 'Chen Danian', title: 'Founder of Shanda Network & Linksure (WiFi Master Key)' },
      { q: 'When I evaluate a company today, "do they know growth hacking" matters as much as "how they build the product".', name: 'Timothy C. Draper', title: 'Legendary Silicon Valley VC · coined "viral marketing" · wrote the foreword' },
      { q: 'Startups often need the wisdom of achieving more with less — acquiring the most resources and users in the cleverest way. That is the wisdom of growth hacking.', name: 'Liu Chengcheng', title: 'CEO of 36Kr' },
      { q: 'The era of crudely buying traffic is over — anyone can do that. Great teams earn the most eyeballs and traffic with the least money.', name: 'Jin Fengchun', title: 'Partner at SAIF Partners' },
      { q: 'Every startup team faces the challenge of growth. May this book help you master the methods and craft of growth hacking — no longer at a loss.', name: 'Feng Dahui', title: 'CTO of DXY (Ding Xiang Yuan)' },
      { q: 'Growth hacking is a fundamental capability of Silicon Valley internet companies, yet China is just getting started. May Fan Bing\'s book bring you inspiration.', name: 'Wang Huadong', title: 'Partner at Matrix Partners China' },
    ],
    fitYes: 'Who it\'s for',
    fitYesList: [
      'Founders worried about user and revenue growth',
      'Frontline product, operations, and marketing practitioners',
      'Students and newcomers aiming at growth roles',
      'Researchers of classic internet growth cases',
    ],
    fitNo: 'Who it\'s not for',
    fitNoList: [
      'Anyone expecting a silver bullet — this book offers methods and cases, not magic',
      'Anyone hunting only the latest platform hacks — read this as a foundation, not as news',
    ],
    authorTag: 'THE AUTHOR',
    authorName: 'Fan Bing (XDash)',
    authorLines: [
      'Among the earliest to introduce and practice Growth Hacking in China',
      'Founder of ZengZhang.AI, 10+ years in marketing consulting, AI frontier practitioner',
      'Served Dongfeng Motor, Huawei Honor, financial institutions, live-commerce MCNs, and more',
      'Also author of the open-source book The FDE Field Guide (fde4.ai)',
    ],
    faqEyebrow: 'FAQ · YOU MAY WONDER',
    faqs: [
      ['Is the full text really free?', 'Yes. The author open-sourced the entire book on GitHub; this site stays in sync with the repo, keeping all original illustrations. You can also download the EPUB for any e-reader.'],
      ['Is this book outdated today?', 'The cases carry their era\'s marks; the methodology does not: PMF, MVP, A/B testing, the AARRR funnel, and viral loops are today\'s growth vocabulary. Read it as a foundation, not as news.'],
      ['Can I still buy the print edition?', 'It was published by Broadview — search "增长黑客 范冰" on major e-commerce or second-hand book platforms. Note: a different translated book by Sean Ellis shares the Chinese title; look for the author Fan Bing.'],
      ['Can I repost or share it?', 'Free reading and non-commercial sharing are welcome — please credit the source and author. Any commercial use (publishing, training, paid adaptations) requires the author\'s written permission.'],
      ['Found a typo or error?', 'Open an Issue or PR on the GitHub repo — this site syncs with the repository.'],
    ],
    closingEyebrow: 'WHY FREE · PARTING WORDS',
    closingTitle: 'The value of knowledge lies in flow, not in hoarding',
    closingLead: 'The author chose to open-source the full text. If this book ever helped you think more clearly about growth, star the GitHub repo — or pass it on to someone who needs it.',
    closingGh: 'Star on GitHub ↗',
    finalCta: 'Read Free Online →',
    finalRisk: 'Free forever · no sign-up · all original illustrations',
    footBrand: 'Growth Hacker · by Fan Bing · Broadview Publishing',
    footGh: 'GitHub Repo',
    footNote: 'Free to read and share — please credit the source',
    footLinks: 'Links',
    dockTop: 'Back to Top ↑',
    dockCta: 'Read Free →',
  },
}

const c = copy[props.lang] || copy.zh
const bookLink = '/book/'
const friendLinks = [
  { label: 'diy-jarvis.com', href: 'https://diy-jarvis.com' },
  { label: 'fde4.ai', href: 'https://fde4.ai' },
  { label: 'xdash.me', href: 'https://xdash.me' },
]
</script>

<template>
  <div class="geek-home">
    <!-- 屏 1 · Hero -->
    <header class="hero">
      <div class="wrap">
        <div class="badge rv d1"><span class="dot"></span>{{ c.badge }}</div>

        <h1 class="hero-title rv d2">
          <span class="dim">{{ c.titleDim }}</span>
          <span class="em">{{ c.titleEm }}</span>
        </h1>
        <div class="hero-sub rv d2">{{ c.heroSub }}</div>
        <div class="hero-author rv d2">{{ c.authorLine }}</div>

        <p class="tagline rv d3">
          <span class="en">{{ c.tagMono }}</span>
          {{ c.tagPre }}<span class="shimmer">{{ c.tagShimmer }}</span>{{ c.tagPost }}
        </p>

        <div class="cta-row rv d4">
          <a class="btn btn-ghost mono" :href="BOOK_REPO" target="_blank" rel="noopener">{{ c.ctaGh }}</a>
          <a class="btn btn-primary" :href="bookLink">{{ c.ctaRead }}</a>
          <a class="btn btn-ghost" :href="EPUB_URL" target="_blank" rel="noopener">{{ c.ctaEpub }}</a>
        </div>

        <div class="hero-infobar rv d5">
          <span v-for="(item, i) in c.info" :key="i">{{ item[0] }}<b v-if="item[1]">{{ item[1] }}</b>{{ item[2] || '' }}</span>
        </div>
      </div>
    </header>

    <div class="divider"></div>

    <!-- 关于本书（封面 + 出版信息） -->
    <section class="block about-band">
      <div class="wrap">
        <div class="eyebrow rv d1">{{ c.aboutEyebrow }}</div>
        <div class="about-grid">
          <div class="about-cover rv d2">
            <img src="/cover.jpeg" alt="《增长黑客》封面" loading="lazy" />
          </div>
          <div class="about-body">
            <h2 class="sec-title rv d2">{{ c.aboutTitle }}</h2>
            <p class="lead rv d3">{{ c.aboutLead }}</p>
            <blockquote class="about-quote rv d4">
              <p>{{ c.aboutQuote }}</p>
              <cite>{{ c.aboutQuoteBy }}</cite>
            </blockquote>
            <ul class="facts rv d5">
              <li v-for="(f, i) in c.facts" :key="i">
                <span class="f-k">{{ f[0] }}</span>
                <span class="f-v">{{ f[1] }}</span>
              </li>
            </ul>
          </div>
        </div>
      </div>
    </section>

    <div class="divider"></div>

    <!-- 概念区（深色分层带） -->
    <section class="block why-band">
      <div class="wrap">
        <div class="eyebrow rv d1">{{ c.whyEyebrow }}</div>
        <h2 class="sec-title rv d2">{{ c.whyTitle }}</h2>
        <p class="lead rv d3">{{ c.whyLead1 }}</p>
        <p class="lead rv d4">{{ c.whyLead2 }}</p>

        <div class="stats why-stats rv d5">
          <div class="stat" v-for="(s, i) in c.whyStats" :key="i">
            <div class="num">{{ s.num }}<span class="u" v-if="s.unit"> {{ s.unit }}</span></div>
            <div class="lbl">{{ s.lbl }}</div>
          </div>
        </div>
      </div>
    </section>

    <div class="divider"></div>

    <!-- 目录区 -->
    <section class="block">
      <div class="wrap">
        <div class="eyebrow rv d1">{{ c.bookEyebrow }}</div>
        <h2 class="sec-title rv d2">{{ c.bookTitle }}</h2>
        <p class="lead rv d3">{{ c.bookLead }}</p>

        <div class="chaps rv d4">
          <a class="chap" v-for="(ch, i) in c.chapters" :key="i" :href="ch[2]">
            <div class="ch-no">{{ ch[0] }}</div>
            <div class="ch-tt">{{ ch[1] }}</div>
          </a>
        </div>

        <p class="book-outro rv d4">
          <template v-for="(p, i) in c.outroParts" :key="i">
            <a v-if="p[0] === 'link'" :href="p[2]">{{ p[1] }}</a>
            <span v-else>{{ p[1] }}</span>
          </template>
        </p>

        <div class="book-cta rv d5">
          <a class="btn btn-primary" :href="bookLink">{{ c.bookCta }}</a>
        </div>
      </div>
    </section>

    <div class="divider"></div>

    <!-- 案例集 -->
    <section class="block cases-band">
      <div class="wrap">
        <div class="eyebrow rv d1">{{ c.casesEyebrow }}</div>
        <h2 class="sec-title rv d2">{{ c.casesTitle }}</h2>
        <p class="lead rv d3">{{ c.casesLead }}</p>

        <div class="cards">
          <div class="card rv" :class="'d' + (i + 1)" v-for="(card, i) in c.cases" :key="i">
            <div class="idx">{{ card.idx }}</div>
            <h3>{{ card.h }}</h3>
            <p>{{ card.p }}</p>
          </div>
        </div>
      </div>
    </section>

    <div class="divider"></div>

    <!-- 推荐语 -->
    <section class="block" id="endorse">
      <div class="wrap">
        <div class="eyebrow rv d1">{{ c.endorseEyebrow }}</div>
        <h2 class="sec-title rv d2">{{ c.endorseTitle }}</h2>

        <div class="quotes rv d3">
          <figure class="quote" v-for="(q, i) in c.quotes" :key="i">
            <blockquote>「{{ q.q }}」</blockquote>
            <figcaption>
              <span class="q-name">{{ q.name }}</span>
              <span class="q-title">{{ q.title }}</span>
            </figcaption>
          </figure>
        </div>

        <p class="book-outro rv d4">
          {{ c.endorseMore }}<a href="/book/02-推荐语">{{ c.endorseMoreLink }} →</a>
        </p>
      </div>
    </section>

    <div class="divider"></div>

    <!-- 适合谁 + 作者 + FAQ -->
    <section class="block pricing" id="author">
      <div class="wrap">
        <div class="fit-grid">
          <div class="fit yes rv d2">
            <h4>{{ c.fitYes }}</h4>
            <ul>
              <li v-for="(li, i) in c.fitYesList" :key="i">{{ li }}</li>
            </ul>
          </div>
          <div class="fit no rv d3">
            <h4>{{ c.fitNo }}</h4>
            <ul>
              <li v-for="(li, i) in c.fitNoList" :key="i">{{ li }}</li>
            </ul>
          </div>
        </div>

        <!-- 作者卡 -->
        <div class="author rv d3">
          <div class="a-tag">{{ c.authorTag }}</div>
          <div class="a-body">
            <div class="a-name">{{ c.authorName }}</div>
            <ul>
              <li v-for="(li, i) in c.authorLines" :key="i">{{ li }}</li>
            </ul>
          </div>
        </div>

        <!-- FAQ -->
        <div class="faq rv d3">
          <div class="faq-eyebrow">{{ c.faqEyebrow }}</div>
          <div class="faq-item" v-for="(f, i) in c.faqs" :key="i">
            <div class="faq-q">{{ f[0] }}</div>
            <div class="faq-a">{{ f[1] }}</div>
          </div>
        </div>

        <div class="final-cta rv d3">
          <a class="btn btn-primary" :href="bookLink">{{ c.finalCta }}</a>
          <p class="cta-risk">{{ c.finalRisk }}</p>
        </div>
      </div>
    </section>

    <div class="divider"></div>

    <!-- 收尾升华区 -->
    <section class="block closing">
      <div class="wrap">
        <div class="eyebrow eyebrow-center rv d1">{{ c.closingEyebrow }}</div>
        <h2 class="closing-title rv d2">{{ c.closingTitle }}</h2>
        <p class="closing-lead rv d3">{{ c.closingLead }}</p>
        <div class="cta-row rv d4">
          <a class="btn btn-primary" :href="bookLink">{{ c.finalCta }}</a>
          <a class="btn btn-ghost" :href="BOOK_REPO" target="_blank" rel="noopener">{{ c.closingGh }}</a>
        </div>
      </div>
    </section>

    <!-- 固底条：滑过第一屏后出现 -->
    <div class="dock" :class="{ show: showDock }">
      <div class="dock-inner">
        <button class="dock-btn" type="button" @click="toTop">{{ c.dockTop }}</button>
        <a class="dock-btn dock-hot" :href="bookLink">{{ c.dockCta }}</a>
      </div>
    </div>

    <!-- 页脚 -->
    <footer class="geek-footer">
      <div class="wrap foot-inner">
        <div class="f-brand"><span class="prompt">$</span> zengzhangheike.com · {{ c.footBrand }}</div>
        <div>
          <a :href="BOOK_REPO" target="_blank" rel="noopener">{{ c.footGh }}</a>
          <span class="sep">｜</span>
          {{ c.footNote }}
        </div>
        <div class="f-links">
          {{ c.footLinks }}<span class="sep">｜</span><template v-for="(l, i) in friendLinks" :key="l.href"><a :href="l.href" target="_blank" rel="noopener">{{ l.label }}</a><span v-if="i < friendLinks.length - 1" class="sep">｜</span></template>
        </div>
      </div>
    </footer>
  </div>
</template>

<style scoped>
/* ============ 基础与变量 ============ */
.geek-home{
  --bg-0:#0A0A0A;
  --bg-1:#0F0F0F;
  --bg-2:#131313;
  --ink:#F2F2F2;
  --ink-2:#B8B8B8;
  --ink-3:#5A5A5A;
  --neon:#FF3B30;
  --neon-dim:rgba(255,59,48,.14);
  --line:rgba(255,255,255,.08);
  --line-strong:rgba(255,255,255,.14);
  --font-display:"Avenir Next","Futura","PingFang SC","Hiragino Sans GB",sans-serif;
  --font-mono:"Menlo","JetBrains Mono","SF Mono",monospace;
  --radius:16px;
  background:var(--bg-0);
  color:var(--ink);
  font-family:var(--font-display);
  font-size:16px;
  line-height:1.75;
  -webkit-font-smoothing:antialiased;
  overflow-x:hidden;
}
.geek-home *{margin:0;padding:0;box-sizing:border-box}
.geek-home ::selection{background:var(--neon);color:#0A0A0A}
/* 注意：不要给 .geek-home a 设 color——scoped attr 会抬高特异性，压过 .btn-primary 等单类色规则 */
.geek-home a{text-decoration:none}

/* 噪点纹理（inline SVG feTurbulence） */
.geek-home::after{
  content:"";
  position:fixed;inset:0;
  pointer-events:none;z-index:999;
  opacity:.035;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}

.wrap{max-width:1120px;margin:0 auto;padding:0 28px}

/* 加载 staggered reveal */
@keyframes rise{
  from{opacity:0;transform:translateY(22px)}
  to{opacity:1;transform:translateY(0)}
}
.rv{opacity:0;animation:rise .8s cubic-bezier(.22,.68,.28,1) forwards}
.d1{animation-delay:.05s}.d2{animation-delay:.15s}.d3{animation-delay:.25s}
.d4{animation-delay:.35s}.d5{animation-delay:.45s}.d6{animation-delay:.55s}
.d7{animation-delay:.65s}.d8{animation-delay:.75s}

/* 装饰 mono 标签 */
.tag{
  font-family:var(--font-mono);
  font-size:11px;
  letter-spacing:.26em;
  text-transform:uppercase;
  color:var(--ink-3);
}
.tag .accent{color:var(--neon)}

/* ============ Hero ============ */
.hero{
  position:relative;
  padding:120px 0 90px;
  overflow:hidden;
  text-align:center;
}
.hero::before{
  content:"";
  position:absolute;top:-22%;left:50%;
  transform:translateX(-50%);
  width:720px;height:720px;
  background:radial-gradient(circle,rgba(255,59,48,.13) 0%,rgba(255,59,48,.045) 42%,transparent 70%);
  pointer-events:none;
}
.hero::after{
  content:"";
  position:absolute;inset:0;
  background-image:
    linear-gradient(rgba(255,255,255,.025) 1px,transparent 1px),
    linear-gradient(90deg,rgba(255,255,255,.025) 1px,transparent 1px);
  background-size:56px 56px;
  mask-image:radial-gradient(ellipse 75% 75% at 50% 28%,#000 20%,transparent 75%);
  -webkit-mask-image:radial-gradient(ellipse 75% 75% at 50% 28%,#000 20%,transparent 75%);
  pointer-events:none;
}
.hero .wrap{position:relative;z-index:2}

.badge{
  display:inline-flex;align-items:center;gap:10px;
  font-family:var(--font-mono);font-size:12px;letter-spacing:.12em;
  color:var(--neon);
  border:1px solid rgba(255,59,48,.4);
  background:var(--neon-dim);
  border-radius:999px;
  padding:7px 16px;
  margin-bottom:34px;
}
.badge .dot{
  width:6px;height:6px;border-radius:50%;background:var(--neon);
  box-shadow:0 0 8px var(--neon);
  animation:pulse 1.8s ease-in-out infinite;
}
@keyframes pulse{50%{opacity:.35}}

h1.hero-title{
  font-size:clamp(42px,7.4vw,80px);
  font-weight:800;
  letter-spacing:-.025em;
  line-height:1.03;
  margin-bottom:10px;
  border:none;
  padding:0;
}
h1 .dim{color:var(--ink-3);display:block}
h1 .em{
  display:block;
  font-family:var(--font-mono);
  letter-spacing:-.01em;
  background:linear-gradient(100deg,#FF3B30 20%,#FF9E8F 40%,#FF3B30 60%);
  background-size:200% 100%;
  -webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:transparent;
  animation:flow 5s linear infinite;
}
@keyframes flow{
  0%{background-position:0% 0}
  100%{background-position:-200% 0}
}
.hero-sub{
  font-size:clamp(19px,2.8vw,30px);
  font-weight:700;letter-spacing:-.01em;
  color:var(--ink);
  margin-top:14px;
}
.hero-author{
  margin-top:10px;
  font-family:var(--font-mono);
  font-size:12.5px;letter-spacing:.28em;
  color:var(--ink-3);
}

.tagline{
  max-width:640px;
  margin:28px auto 0;
  font-size:17px;color:var(--ink-2);line-height:1.8;
}
.tagline .en{
  font-family:var(--font-mono);
  font-size:14px;color:var(--ink-3);
  display:block;margin-bottom:6px;letter-spacing:.02em;
}
.tagline .shimmer{
  background:linear-gradient(100deg,var(--ink) 30%,var(--neon) 50%,var(--ink) 70%);
  background-size:200% 100%;
  -webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:transparent;
  animation:flow 6s linear infinite;
  font-weight:600;
}

.cta-row{display:flex;gap:14px;margin-top:40px;flex-wrap:wrap;justify-content:center}
.btn{
  display:inline-flex;align-items:center;gap:8px;
  font-size:15px;font-weight:600;
  padding:14px 28px;border-radius:12px;
  transition:transform .18s,box-shadow .25s,background .2s,border-color .2s;
  letter-spacing:.02em;
}
.btn-primary{
  background:var(--neon);color:#fff;font-weight:700;
  box-shadow:0 0 0 rgba(255,59,48,0);
}
.btn-primary:hover{
  transform:translateY(-2px);
  box-shadow:0 8px 32px rgba(255,59,48,.35);
}
.btn-ghost{
  border:1px solid var(--line-strong);color:var(--ink);
  background:rgba(255,255,255,.02);
}
.btn-ghost:hover{border-color:rgba(255,59,48,.55);color:var(--neon);transform:translateY(-2px)}
.btn-ghost.mono{font-family:var(--font-mono);font-size:13px}

.hero-infobar{
  margin-top:56px;
  padding-top:22px;
  border-top:1px solid var(--line);
  font-family:var(--font-mono);
  font-size:12.5px;letter-spacing:.06em;
  color:var(--ink-3);
  display:flex;gap:0;flex-wrap:wrap;
  justify-content:center;
}
.hero-infobar span{padding:0 18px;border-left:1px solid var(--line)}
.hero-infobar span:first-child{padding-left:0;border-left:none}
.hero-infobar b{color:var(--neon);font-weight:600}

/* 分隔线 */
.divider{height:1px;background:var(--line);max-width:1120px;margin:0 auto}

/* 深色分层带 */
.why-band,.cases-band{background:var(--bg-1)}

/* 锚点落点补偿 sticky 导航高度 */
#endorse,#author{scroll-margin-top:84px}

/* ============ 区块通用 ============ */
section.block{padding:96px 0}
.eyebrow{
  font-family:var(--font-mono);
  font-size:12px;letter-spacing:.28em;text-transform:uppercase;
  color:var(--neon);
  margin-bottom:16px;
  display:flex;align-items:center;gap:12px;
}
.eyebrow::before{content:"";width:28px;height:1px;background:var(--neon)}
h2.sec-title{
  font-size:clamp(28px,4.2vw,44px);
  font-weight:800;letter-spacing:-.02em;line-height:1.15;
  margin-bottom:22px;
  border:none;padding:0;
}
.lead{font-size:16.5px;color:var(--ink-2);max-width:780px;line-height:1.9}
.lead + .lead{margin-top:16px}

/* ============ 关于本书（封面 + 信息） ============ */
.about-grid{
  display:grid;grid-template-columns:280px 1fr;gap:56px;
  align-items:start;margin-top:28px;
}
.about-cover img{
  width:100%;display:block;
  border:1px solid var(--line-strong);
  border-radius:12px;
  box-shadow:0 24px 64px rgba(255,59,48,.14),0 8px 28px rgba(0,0,0,.5);
  transition:transform .3s,box-shadow .3s;
}
.about-cover img:hover{
  transform:translateY(-4px) rotate(-.6deg);
  box-shadow:0 32px 80px rgba(255,59,48,.22),0 12px 36px rgba(0,0,0,.55);
}
.about-quote{
  margin:26px 0 0;
  border-left:2px solid var(--neon);
  padding:4px 0 4px 22px;
}
.about-quote p{font-size:16px;color:var(--ink);line-height:1.9}
.about-quote cite{
  display:block;margin-top:10px;font-style:normal;
  font-family:var(--font-mono);font-size:12px;letter-spacing:.12em;
  color:var(--ink-3);
}
.facts{list-style:none;margin-top:28px;border-top:1px solid var(--line)}
.facts li{
  display:flex;gap:18px;align-items:baseline;
  padding:10px 0;border-bottom:1px solid var(--line);
  font-size:14px;
}
.facts .f-k{
  flex:none;width:64px;
  font-family:var(--font-mono);font-size:11px;letter-spacing:.2em;
  text-transform:uppercase;color:var(--ink-3);
}
.facts .f-v{color:var(--ink-2)}

/* ============ Stats 数字墙 ============ */
.stats{
  display:grid;grid-template-columns:repeat(4,1fr);
  border:1px solid var(--line);border-radius:var(--radius);
  margin:52px 0 0;overflow:hidden;
  background:var(--bg-0);
}
.why-stats .stat .num{font-size:clamp(22px,2.6vw,32px)}
.stat{
  padding:30px 26px;
  border-left:1px solid var(--line);
}
.stat:first-child{border-left:none}
.stat .num{
  font-size:clamp(26px,3.2vw,38px);font-weight:800;letter-spacing:-.02em;
  color:var(--ink);
}
.stat .num .u{color:var(--neon);font-size:.6em;font-family:var(--font-mono);margin-left:2px}
.stat .lbl{
  font-family:var(--font-mono);font-size:11px;
  letter-spacing:.22em;text-transform:uppercase;
  color:var(--ink-3);margin-top:6px;
}

/* ============ 案例 6 卡 ============ */
.cards{
  display:grid;grid-template-columns:repeat(3,1fr);gap:20px;
  margin-top:44px;
}
.card{
  background:var(--bg-0);
  border:1px solid var(--line);
  border-radius:var(--radius);
  padding:28px 26px;
  position:relative;
  transition:border-color .25s,box-shadow .25s,transform .2s;
}
.card:hover{
  border-color:rgba(255,59,48,.5);
  box-shadow:0 0 28px rgba(255,59,48,.10),inset 0 0 0 1px rgba(255,59,48,.12);
  transform:translateY(-3px);
}
.card .idx{
  font-family:var(--font-mono);font-size:11px;
  letter-spacing:.24em;color:var(--neon);
  margin-bottom:14px;
}
.card h3{font-size:17px;font-weight:700;margin-bottom:8px}
.card p{font-size:13.8px;color:var(--ink-2);line-height:1.75}

/* ============ 推荐语 ============ */
.quotes{
  display:grid;grid-template-columns:repeat(2,1fr);gap:20px;
  margin-top:36px;
}
.quote{
  background:var(--bg-1);
  border:1px solid var(--line);
  border-radius:var(--radius);
  padding:28px 30px;
  display:flex;flex-direction:column;
  transition:border-color .25s,box-shadow .25s,transform .2s;
}
.quote:hover{
  border-color:rgba(255,59,48,.45);
  box-shadow:0 0 26px rgba(255,59,48,.10);
  transform:translateY(-3px);
}
.quote blockquote{
  font-size:15px;color:var(--ink);line-height:1.9;flex:1;
}
.quote figcaption{
  margin-top:18px;padding-top:14px;
  border-top:1px solid var(--line);
  display:flex;flex-direction:column;gap:2px;
}
.q-name{font-size:14px;font-weight:700;color:var(--neon)}
.q-title{
  font-family:var(--font-mono);font-size:11.5px;letter-spacing:.06em;
  color:var(--ink-3);
}

/* 适合 / 不适合 */
.fit-grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.fit{
  border:1px solid var(--line);border-radius:var(--radius);
  padding:28px 30px;background:var(--bg-1);
}
.fit h4{
  font-family:var(--font-mono);font-size:12px;
  letter-spacing:.24em;text-transform:uppercase;
  margin-bottom:16px;
}
.fit.yes h4{color:var(--neon)}
.fit.no h4{color:var(--ink-3)}
.fit ul{list-style:none}
.fit li{
  font-size:14px;color:var(--ink-2);line-height:1.8;
  padding-left:24px;position:relative;margin-bottom:8px;
}
.fit.yes li::before{content:"→";position:absolute;left:0;color:var(--neon);font-family:var(--font-mono)}
.fit.no li::before{content:"×";position:absolute;left:2px;color:var(--ink-3);font-family:var(--font-mono)}
.fit.no li{color:var(--ink-3)}

/* 作者卡 */
.author{
  margin-top:44px;
  border:1px solid var(--line);border-radius:var(--radius);
  padding:28px 30px;background:var(--bg-1);
  display:flex;gap:22px;align-items:flex-start;
}
.author .a-tag{
  font-family:var(--font-mono);font-size:11px;letter-spacing:.22em;
  text-transform:uppercase;color:var(--neon);white-space:nowrap;
  padding-top:6px;
}
.author .a-name{font-size:22px;font-weight:800;letter-spacing:-.01em;margin-bottom:10px}
.author ul{list-style:none}
.author li{
  font-size:14px;color:var(--ink-2);line-height:1.9;
  padding-left:22px;position:relative;
}
.author li::before{content:"→";position:absolute;left:0;color:var(--neon);font-family:var(--font-mono)}

/* FAQ */
.faq{margin-top:44px}
.faq-eyebrow{
  font-family:var(--font-mono);font-size:11px;
  letter-spacing:.24em;text-transform:uppercase;
  color:var(--ink-3);margin-bottom:18px;
}
.faq-item{
  border-top:1px solid var(--line);
  padding:18px 0;
}
.faq-item:last-child{border-bottom:1px solid var(--line)}
.faq-q{font-size:15px;font-weight:700;color:var(--ink);margin-bottom:6px}
.faq-q::before{content:"Q ";color:var(--neon);font-family:var(--font-mono);margin-right:6px}
.faq-a{font-size:14px;color:var(--ink-2);line-height:1.85;padding-left:24px}

/* 主 CTA */
.final-cta{margin-top:56px;text-align:center}
.final-cta .btn{font-size:16px;padding:17px 44px}
.cta-risk{
  margin-top:16px;font-size:14px;font-weight:600;color:var(--ink-2);
}
.cta-risk::before{content:"✓ ";color:var(--neon);font-family:var(--font-mono)}

/* ============ 页脚 ============ */
.geek-footer{
  border-top:1px solid var(--line);
  padding:38px 0 110px; /* 底部余量补偿固底条遮挡 */
  background:var(--bg-0);
}
.foot-inner{
  display:flex;justify-content:space-between;align-items:center;
  flex-wrap:wrap;gap:14px;
  font-size:13px;color:var(--ink-3);
}
.foot-inner .f-brand{font-family:var(--font-mono);letter-spacing:.04em}
.foot-inner .f-brand .prompt{color:var(--neon)}
.foot-inner a{transition:color .2s}
.foot-inner a:hover{color:var(--neon)}
.foot-inner .sep{margin:0 12px;color:var(--line-strong)}
.foot-inner .f-links{font-family:var(--font-mono);letter-spacing:.04em}
.foot-inner .f-links a{color:var(--ink-3)}

/* ============ 收尾升华区 ============ */
.closing{
  position:relative;
  text-align:center;
  overflow:hidden;
}
.closing::before{
  content:"";
  position:absolute;bottom:-30%;left:50%;
  transform:translateX(-50%);
  width:720px;height:520px;
  background:radial-gradient(ellipse,rgba(255,59,48,.10) 0%,transparent 65%);
  pointer-events:none;
}
.closing .wrap{position:relative;z-index:2}
.eyebrow-center{justify-content:center}
.eyebrow-center::before{display:none}
.closing-title{
  font-size:clamp(28px,4.6vw,48px);
  font-weight:800;letter-spacing:-.02em;line-height:1.2;
  max-width:880px;margin:0 auto;
  border:none;padding:0;
  background:linear-gradient(100deg,#F2F2F2 55%,#FF3B30 85%);
  background-size:200% 100%;
  -webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:transparent;
}
.closing-lead{
  max-width:640px;margin:26px auto 0;
  font-size:16.5px;color:var(--ink-2);line-height:1.9;
}
.closing .cta-row{justify-content:center}

/* ============ 章节流 ============ */
.chaps{
  display:grid;grid-template-columns:repeat(4,1fr);gap:16px;
  margin-top:44px;
}
.chap{
  display:block;
  border:1px solid var(--line);border-radius:12px;
  padding:20px 22px;background:var(--bg-1);
  transition:border-color .25s,box-shadow .25s,transform .2s;
}
.chap:hover{
  border-color:rgba(255,59,48,.45);
  box-shadow:0 0 20px rgba(255,59,48,.08);
  transform:translateY(-2px);
}
.chap:hover .ch-tt{color:var(--neon)}
.chap .ch-no{
  font-family:var(--font-mono);font-size:12px;
  letter-spacing:.2em;color:var(--neon);margin-bottom:8px;
}
.chap .ch-no::after{content:" ↗"}
.chap .ch-tt{font-size:15px;font-weight:700;color:var(--ink);line-height:1.5;transition:color .2s}
.book-outro{
  margin-top:28px;font-size:13.5px;color:var(--ink-3);line-height:1.9;
  max-width:760px;
}
.book-outro a{
  color:var(--ink-2);
  border-bottom:1px dashed rgba(255,59,48,.4);
  transition:color .2s,border-color .2s;
}
.book-outro a:hover{color:var(--neon);border-bottom-color:var(--neon)}
.book-cta{margin-top:36px}

/* ============ 固底条 ============ */
.dock{
  position:fixed;left:0;right:0;bottom:0;z-index:20; /* 低于 VPNav(30)，不压移动端全屏菜单 */
  transform:translateY(110%);
  opacity:0;
  visibility:hidden;
  transition:transform .45s cubic-bezier(.22,.68,.28,1),opacity .45s,visibility .45s;
  pointer-events:none;
}
.dock.show{
  transform:translateY(0);
  opacity:1;
  visibility:visible;
  pointer-events:auto;
}
.dock-inner{
  max-width:560px;margin:0 auto 18px;
  display:flex;gap:12px;justify-content:center;
  padding:12px 16px;
  background:rgba(15,15,15,.88);
  backdrop-filter:blur(14px);
  -webkit-backdrop-filter:blur(14px);
  border:1px solid var(--line-strong);
  border-radius:16px;
  box-shadow:0 12px 40px rgba(0,0,0,.55);
}
.dock-btn{
  font-family:var(--font-mono);font-size:13px;letter-spacing:.04em;
  padding:11px 22px;border-radius:10px;cursor:pointer;
  border:1px solid var(--line-strong);
  background:transparent;color:var(--ink);
  transition:border-color .2s,color .2s,box-shadow .25s,transform .18s;
}
.dock-btn:hover{border-color:rgba(255,59,48,.55);color:var(--neon)}
.dock-btn.dock-hot{
  background:var(--neon);border-color:var(--neon);color:#fff;font-weight:700;
}
.dock-btn.dock-hot:hover{
  color:#fff;
  box-shadow:0 6px 26px rgba(255,59,48,.4);
  transform:translateY(-1px);
}
@supports (padding: env(safe-area-inset-bottom)){
  .dock-inner{margin-bottom:calc(18px + env(safe-area-inset-bottom))}
}

/* ============ 响应式 ============ */
@media (max-width:960px){
  .about-grid{grid-template-columns:220px 1fr;gap:36px}
  .chaps{grid-template-columns:repeat(2,1fr)}
  .cards{grid-template-columns:repeat(2,1fr)}
  .quotes{grid-template-columns:1fr}
  .stats{grid-template-columns:repeat(2,1fr)}
  .stat:nth-child(3){border-left:none}
  .stat:nth-child(n+3){border-top:1px solid var(--line)}
  .fit-grid{grid-template-columns:1fr}
}
@media (max-width:720px){
  .hero{padding:76px 0 64px}
  .about-grid{grid-template-columns:1fr;gap:28px}
  .about-cover{max-width:220px}
  .chaps{grid-template-columns:1fr 1fr}
  .dock-inner{max-width:calc(100% - 24px)}
  .cards{grid-template-columns:1fr}
  section.block{padding:68px 0}
  .author{flex-direction:column;gap:10px}
}
@media (prefers-reduced-motion:reduce){
  .geek-home *,.geek-home *::before,.geek-home *::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}
  .rv{opacity:1}
}
</style>
