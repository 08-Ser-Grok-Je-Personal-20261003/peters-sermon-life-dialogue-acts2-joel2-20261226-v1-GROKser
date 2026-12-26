# 彼得的讲道引发了一场触及人生问题的对话 · 讲章学习站

## 三个链接

| | 链接 |
|---|---|
| **GitHub 仓库** | **<https://github.com/08-Ser-Grok-Je-Personal-20261003/peters-sermon-life-dialogue-acts2-joel2-20261226-v1-GROKser>** |
| **GitHub Pages** | **<https://08-ser-grok-je-personal-20261003.github.io/peters-sermon-life-dialogue-acts2-joel2-20261226-v1-GROKser/>** |
| **Surge** | **<https://peters-sermon-life-dialogue-acts2-joel2-20261226-v1-grokser.surge.sh>** |

> 诗歌：圣诗第7首；韵诗第27篇1–2节；韵诗第21篇1–3节；圣诗第58首（婴儿洗）；诗篇／韵诗23篇（只列编号，不含歌词）
> 读经：**约珥书 2:28–32；使徒行传 2:14–41**　证经：**使徒行传 2:37–39**
> 题目：**彼得的讲道引发了一场触及人生问题的对话**
> 在这场对话中，我们听见：一、一个迫切的问题　二、一个福音的回答　三、一个慷慨的应许

这是一个多页静态讲章学习站，全部用简体中文，按欧陆改革宗传统编写：三项联合信条（海德堡要理问答、比利时信条、多特信经）加三大普世信经。

- 纯静态，不用 CDN，使用系统中文字体。
- 亮色／深色、玻璃拟态、可折叠目录、可折叠的讨论答案、响应式布局。五旬节火焰与圣约应许主题。
- 主线：彼得讲道之后，众人扎心发问；福音回答悔改、受洗、赦罪与圣灵；应许给儿女和远方的人，锚定在神的呼召。
- 页面用相对链接，放在仓库根目录或 GitHub Pages 子路径下都可以打开。
- 各页的注释说明、图例、配色说明放在页底。

版本：**v1（2026-12-26）**，变更见 [CHANGELOG.md](CHANGELOG.md)。

## 大纲

1. 五旬节：圣灵浇灌，各国朝圣者听见乡谈。
2. 读经：约珥书的圣灵应许；彼得引用约珥、诗篇16与诗篇110。
3. 证经：徒2:37–39，扎心发问，悔改受洗，应许展开。
4. 第一点：一个迫切的问题——「我们当怎样行？」
5. 第二点：一个福音的回答——悔改、受洗、赦罪、圣灵。
6. 第三点：一个慷慨的应许——你们、儿女、远方、主所召来。

## 页面一览

**核心页面（顶部导航）**

| 文件 | 内容 |
|---|---|
| `index.html` | 首页：一句话总结、最感动的3点、三点、学习路径 |
| `sermon.html` | **讲章**：三点逐节、约珥书2章与使徒行传2章对照、常见误区与改革宗正解 |
| `background.html` | 背景·地图：五旬节与约珥书、朝圣者来源与耶路撒冷示意图 |
| `discussion.html` | 14 道讨论题；答案分析可折叠 |
| `memory.html` | 记忆：一句话总结、最感动的3点、口诀、一页回忆、导图、三条流程、总表、翻转卡片 |
| `creeds.html` | 三大信经干净阅读与背诵 |
| `compare.html` | 三大信经对比：为什么是三份而不是一份 |
| `worship.html` | 诗歌只列编号；韵诗暂按篇号附诗篇和合本 |

**参考资料（菜单「页面」中）**

| 文件 | 内容 |
|---|---|
| `tfu.html` | 信条精选（原文）。威斯敏斯特仅转述 |
| `extension.html` | 大图景、四个闭环、五个视角、教会与远方 |
| `hc.html` `bc.html` `cd.html` | 海德堡要理问答、比利时信条、多特信经全文 |
| `sources.html` | 资料来源与逐字核对报告 |
| `404.html` | 未找到页面 |

## 目录结构

```
├── *.html                 # 生成结果（连同 assets/ 即可部署）
├── assets/style.css       # 亮／暗、玻璃拟态、响应式、动画
├── assets/app.js          # 主题、可折叠目录、背诵、翻转卡片
├── content/*.html         # 源：front-matter + HTML + {{宏}}
├── data/
│   ├── bop.json           # ccifellowship.org 的信经／信条文本
│   ├── cuv_used.json      # 本站用到的和合本章节
│   └── source_pages/      # 信经简介等被引用页面的存档
├── tools/
│   ├── build.py           # 生成器（引句必须是原文子串）
│   ├── maps.py            # 示意图与导图、流程
│   ├── verify.py          # 在线重抓并逐字比对
│   ├── qa.py linkcheck.py # 375／768／1280 与深色、对比度；站内链接
│   ├── fetch/             # 重新抓取信条与和合本
│   └── deploy_surge.sh    # 部署到 surge（用本机已登录账号，不存密码）
└── reports/               # verify 与 qa 的结果（截图不入库）
```

## 如何修改内容

1. 编辑 `content/*.html`。开头是 front-matter（`title` `h1` `lead` `badges`，以 `---` 结束）。
2. **信经与信条不要手打**，用宏注入。构建时会断言引句是来源原文的子串：

| 宏 | 作用 |
|---|---|
| `{{bible:徒2:37-39\|hl=37,38,39}}` / `{{bq:徒2:39}}` | 和合本经文块 / 行内引句 |
| `{{hc:74}}` `{{hcm:74}}` `{{hcq:74\|片段}}` | 海德堡问答 |
| `{{bc:34}}` `{{bcq:34\|片段}}` | 比利时信条 |
| `{{cd:34.17}}` `{{cdq:34.17\|片段}}` | 多特信经（`34` 表示第三、四项） |
| `{{crq:apostles\|片段}}` | 三大信经引句 |
| `{{ccq:源键\|片段}}` | 已存档页面的引句 |
| `{{map:pilgrims}}` | `pilgrims` `jerusalem` `mindmap` `compare` `scenes` `path-dialogue` `path-history` `path-covenant` `loop-redemptive` `triad` |

3. 生成：`python3 tools/build.py`（Python 3.10+，`beautifulsoup4`）。和合本全文放在 `_src/cuv/cuv.json`（已列入 `.gitignore`）；若没有这份缓存，生成器使用已提交的 `data/cuv_used.json`。
4. 检查：

   ```bash
   python3 tools/verify.py
   python3 tools/build.py
   python3 tools/linkcheck.py
   python3 tools/qa.py
   ```

5. 重新抓取（可选）：在 `_src` 中运行 `tools/fetch/` 下的脚本。`_src/` 已列入 `.gitignore`，原始抓取缓存不入库。

## 核对结果

2026-12-26 在线核对，全部通过：

| 检查 | 结果 |
|---|---|
| `tools/verify.py` | **ALL PASS**。在线重抓 ccifellowship.org 页面 159 个。引句 37/37，海德堡问答块 155/155，比利时条文块 42/42，多特条文块 76/76，经文引证 256/256，三大信经全文 3/3，信经简介 3/3，信条简介 4/4，站内／外部片段 14/14，和合本 44/44。HC=129、BC=37、CD=63。 |
| `tools/linkcheck.py` | **715** 条站内链接，**0** 个问题（15 页）。 |
| `tools/qa.py` | **15** 页 × 375／768／1280，亮色与深色都测，共 **90** 项，**0** 失败。含溢出、重叠、锚点、页底注释，以及亮／暗对比度。 |

## 部署

本仓库按 GitHub Pages 从 `main` 的根目录发布（已含 `.nojekyll`）。本页列出的 Pages 与 Surge 地址是预定发布位置；本次提交不执行部署，也不合并。

**GitHub Pages**（仓库根目录）：

```bash
gh api -X POST repos/08-Ser-Grok-Je-Personal-20261003/peters-sermon-life-dialogue-acts2-joel2-20261226-v1-GROKser/pages \
  -f 'source[branch]=main' -f 'source[path]=/'
```

**Surge**（使用本机已经登录的账号，仓库里不写密码或令牌）：

```bash
npx surge whoami
tools/deploy_surge.sh
```

默认域名：`peters-sermon-life-dialogue-acts2-joel2-20261226-v1-grokser.surge.sh`。

## 资料来源与诚实说明

- 三大信经、海德堡要理问答、比利时信条、多特信经的中文全部来自 [ccifellowship.org](https://ccifellowship.org)，由 `tools/verify.py` 在线核对（见 `sources.html`）。
- 信经对比页若引用站内简介或恩约教会「我们的信仰」中的句子，同样只引用已抓取页面里的原句。
- 经文：和合本（getbible.net `cus`）。路加福音1:2、使徒行传1:25、歌罗西书2:21 在该数据中只显示「a」，本站未引用这些节。
- 地图是手绘示意图，不是比例图。文字写在色块内。五旬节聚集地点经文未说明。
- **未抓取、只作转述的内容**都在 `sources.html` 标明：威斯敏斯特标准、希腊文字词、年代近似说法、加尔文。不把未打开的注释页写成引文。
- 诗歌只列编号。韵诗篇号对应诗篇是假定，不代表已核对某一教会的诗本。
- 约珥书2:28–32＝希伯来文约珥书3:1–5。五旬节与西奈的关联是后来犹太传统。
- 这不是任何堂会的正式决议。

## 许可

站点自写内容供教会与个人学习。信经和信条文本的版权与使用条件以 ccifellowship.org 为准；和合本为公有领域。
