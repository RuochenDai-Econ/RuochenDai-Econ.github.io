# Ruochen Dai — academic website

Personal academic website for GitHub Pages, inspired by the clear research layout of [Xianglong Sean Kong](https://www.xianglong-kong.com/research).

## 本地查看

在项目文件夹运行：

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

浏览器打开 http://127.0.0.1:8765 。按 Ctrl+C 停止。

## 修改内容

- `content/profile.json`：简介、职位、邮箱和 CV 文件路径。
- `content/papers.json`：论文标题、作者（保留论文署名顺序）、期刊、年份、卷（`volume`）、期（`number`）、页码（`pages`，用 `--` 连接）、文章编号（`article_number`）、摘要、PDF 和 DOI。
- `content/coverage.json`：按论文列出戴若尘参与署名的解读（`Author commentary`）、研究报道（`Media coverage`）、政策报告或简报引用（`Policy citation`）和经济学综述（`Review article`）。不收录合作者的个人访谈或一般学术论文的引用。综述优先核对 Annual Review of Economics、JEP、JEL 等期刊，标明引用页码及所引版本。首页精选可从作者解读、研究报道和政策引用中选取，同时填写简短介绍 `highlight` 和出处 `outlet`，与论文页共用链接。
- `content/earlier-research.json`：可选的早期研究列表。已列为 Working Papers 的论文统一在 `content/papers.json` 维护。
- `content/grants.json`：主页与 CV 共用的两个基金项目，保留可核实的名称、类别、编号和执行期；新项目英文标题为中文标题的译名。
- `papers/`：对外提供的论文 PDF 与 BibTeX。
- `cv/ruochen-dai-cv.pdf`：公开 CV。论文与网页共用 `content/papers.json`；手机号和具体办公室不公开。旧的 2025 PDF 地址也提供同一份更新内容，以兼容已分享链接。
- `cv/source/`：公开 CV 的排版模板、生成后的 LaTeX 和样式文件，不含隐私信息。
- `assets/style.css`：字号、颜色、间距与手机布局。
- `scripts/build.py`：用 Python 标准库生成首页、三个独立论文分类页和 BibTeX。网站运行不依赖 Python 或 JavaScript。

修改内容后运行：

```sh
python3 scripts/build.py
```

将内容文件与生成的 HTML、BibTeX 一起提交。新增论文时在 `content/papers.json` 增加一条记录，并将 PDF 放入 `papers/`。`status` 只使用 `publication` 或 `working-paper`。`language` 使用 `en` 或 `zh`。`id` 必须唯一，并与 PDF 文件名对应。没有 DOI 时保留空字符串；不编造期刊或复制材料链接。

## 内容核对

本次收到 19 个 PDF，按标题、作者、DOI 和页数识别并合并 3 组重复论文，列出 16 篇：14 篇 Publications（含 forthcoming）与 2 篇 Working Papers。分组按作者本人确认：

- `Community Networks and Entrepreneurship in a Developing Economy`：Working Paper。
- `Export Destinations, Quality, and Automation: Evidence from China`：Working Paper；文件名中的 JIE 不作为发表信息。
- `Serial Entrepreneurship in China`：Publications，AEJ: Macroeconomics, 2027, 19(1), 230–264。

标题、署名与摘要以用户提供的论文为准，PDF 本身未修改。摘要仅整理 PDF 换行、断词和排版字符，不改写研究内容。任职与研究兴趣参考用户的 CV 和 [中央财经大学教师页](https://econ.cufe.edu.cn/info/1033/6641.htm)。教师页与论文标题存在差异时使用论文首页标题。中文论文保留中文标题和摘要。

`.work/` 保存本地原始 CV 源码、解析结果和验证记录，已被 Git 忽略，不上传到网站。原始 Dropbox 文件不作修改。网页只包含明确准备好的公开文件。

## GitHub Pages

目标仓库为 `RuochenDai-Econ/RuochenDai-Econ.github.io`。在仓库 Settings → Pages 中选择 Deploy from a branch，分支 `main`，目录 `/ (root)`。`.nojekyll` 允许直接提供这些静态文件。

目标地址：https://ruochendai-econ.github.io/

作者论文与照片的相关权利保留；本仓库不对这些材料授予额外使用许可。

## 论文分类与引文

Research 下的 English Publications、中文发表、Working Papers 分别显示 6、8、4 篇论文；摘要用原生 HTML details 默认收起，不依赖 JavaScript。

BibTeX 将卷、期、页码分别输出为 `volume`、`number`、`pages`。为兼容传统 BibTeX 样式，Elsevier 文章编号也输出在 `pages` 中；`note` 记录 Forthcoming、Working paper 或明确的审稿状态；R&R 和 conditional acceptance 的期刊不写入已发表文献的 `journal` 字段。没有正式卷期的论文不编造卷期。网页与 BibTeX 共用这些结构化字段。

本轮核对以所提供 PDF 为基础，并补充 [JLEO 正式卷期 42(3):906–933](https://academic.oup.com/jleo/issue/42/3)、[AEJ 正式卷期 19(1):230–264](https://www.aeaweb.org/articles?id=10.1257/mac.20240030)、[经济管理学刊 3(2):55–82](https://ccj.pku.edu.cn/article/info?id=581530139787333)。

## 同步更新 CV

论文记录修改后，依次运行 `python3 scripts/build.py` 和 `python3 scripts/build_cv.py`。后者需要 XeLaTeX 和 ctex/Fandol 字体，生成公开 PDF；编译临时文件保存在 `.work/cv-build/`。`cv/source/template.tex` 保留原 CV 的非论文履历，论文条目自动插入生成 `main.tex`。Overleaf 原始项目未修改。

## Google 收录

网站允许搜索引擎抓取，四个页面在 `sitemap.xml` 中列出，页面有 canonical 地址。首页标题包含英文名、中文名、经济学家身份和 CUFE，并提供 Person 结构化信息。

2026-11-03 已完成 Google Search Console 的 URL-prefix 属性验证，并提交首页编入索引请求；Google 确认首页已加入优先抓取队列。提交前的检查结果为“Google 无法识别此网址”，无历史抓取记录。站点地图已提交并重试一次，但当时仍显示“无法抓取”；公开 sitemap 返回 HTTP 200、XML 可正常解析，robots.txt 允许抓取，需后续在 Search Console 复查 Google 的读取结果。请求成功不等于已经收录，抓取与排名由 Google 决定，不能保证时点或名次。

`google92727e976e64f264.html` 是网站所有权验证文件，应保持在网站根目录，以维持验证状态。

发布前运行 `python3 scripts/check_search_metadata.py`，检查四个页面的 canonical 与 og:url 均指向本页，并与 sitemap 一致。2026-11-03 修复了导航循环覆盖页面路径、导致 canonical 拼接为无效域名的问题。

2026-11-05 根据作者确认，Community Networks 标为 Journal of the European Economic Association 的 Revise and resubmit；新增 An Anatomy of Central State-Owned Enterprises in China（与 Loren Brandt、Xiaobo Zhang 合作），标为 Journal of Comparative Economics 的 Conditional acceptance。两篇保留在 Working Papers。网站和 CV 共 17 篇，仍有 16 个论文 PDF；新条目尚无提供的年份、PDF 或摘要，因此不生成这些信息和下载链接。


## CER Open Data

`cer-open-data/` lists selected sources used by CER studies. It contains English names with Chinese supporting labels, source and access information, and paired article and Dataverse DOIs. Common datasets are grouped; study-specific distributors and access conditions remain separate when they differ.

Edit `content/cer_open_data.json` (index descriptions and bibliographic metadata only) and run `python3 scripts/build.py`, then `python3 scripts/check_search_metadata.py`. `scripts/cer_open_data.py` renders the table and `assets/cer-open-data.css` supplies its scoped styling. Do not add research data, author archives, internal review records or detailed sample attachments.

### Publication boundary

CER Open Data publishes index descriptions and DOI/source links only. No research data may be uploaded to this homepage, including public, private, raw, cleaned, anonymized, aggregated or sample data. Materials privately sent by authors to the editor must never be uploaded or reproduced in webpage content.

Brief descriptions may summarize publicly released READMEs or official public documentation: who produced or provides a dataset and what information it contains. They must not reveal details known only from private materials. Do not upload original author documentation, research programs, archives, correspondence, logs, internal reviews, data screenshots or sample-count attachments.

Website code and descriptive index metadata may be maintained, with no embedded research records. Review an explicit changed-file allowlist before each publication and verify the actual remote commit afterwards. See [AGENTS.md](AGENTS.md) for the persistent publication rules.
