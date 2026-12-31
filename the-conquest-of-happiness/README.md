# 《幸福之路》（*The Conquest of Happiness*）中英文对照版

- **作者**：伯特兰·罗素（Bertrand Russell）
- **底本**：London: George Allen & Unwin Ltd，1930 年 10 月首版，1932 年 11 月第 5 次印刷版（原版扫描件见 [source/2015.222834.The-Conquest.pdf](./source/2015.222834.The-Conquest.pdf)）
- **体量统计**：全书共 17 章（另含卷首惠特曼题词与罗素前言），精校英文正文约 **57,161 词**，中文精译约 **87,590 字**，中英文自然段 1:1 严格交替对照，保留全部 4 条原书脚注。

---

## 阅读入口

- **Markdown 完整合集**：[The-Conquest-of-Happiness-Bilingual.md](./The-Conquest-of-Happiness-Bilingual.md)
- **AsciiDoc 完整合集（单文件）**：[The-Conquest-of-Happiness-Bilingual.adoc](./The-Conquest-of-Happiness-Bilingual.adoc)
- **AsciiDoc 模块化主文件（`include::` 组织）**：[book.adoc](./book.adoc)（引用 [chapters_adoc/](./chapters_adoc) 分章文件）
- **阅读器交付包（`dist/`）**：
  - **结构化 JSON（iOS / SwiftUI `Codable`）**：[dist/book.json](./dist/book.json)
  - **预编译单文件 HTML（支持双语/纯英/纯中与主题切换）**：[dist/The-Conquest-of-Happiness-Bilingual.html](./dist/The-Conquest-of-Happiness-Bilingual.html)
  - **标准 EPUB 3 电子书**：[dist/The-Conquest-of-Happiness-Bilingual.epub](./dist/The-Conquest-of-Happiness-Bilingual.epub)
- **翻译规范与术语表**：[TRANSLATION_BIBLE.md](./TRANSLATION_BIBLE.md)
- **原版扫描 PDF**：[source/2015.222834.The-Conquest.pdf](./source/2015.222834.The-Conquest.pdf)

---

## 分章节目录

- [Front Matter / 卷首题词与前言](./chapters_bilingual/00-frontmatter.md)

### Part I: Causes of Unhappiness / 第一编：不幸福的原因

1. [Chapter I: What Makes People Unhappy? / 第一章：什么使人不幸福？](./chapters_bilingual/01-what-makes-people-unhappy.md)
2. [Chapter II: Byronic Unhappiness / 第二章：拜伦式的不幸](./chapters_bilingual/02-byronic-unhappiness.md)
3. [Chapter III: Competition / 第三章：竞争](./chapters_bilingual/03-competition.md)
4. [Chapter IV: Boredom and Excitement / 第四章：无聊与刺激](./chapters_bilingual/04-boredom-and-excitement.md)
5. [Chapter V: Fatigue / 第五章：疲劳](./chapters_bilingual/05-fatigue.md)
6. [Chapter VI: Envy / 第六章：嫉妒](./chapters_bilingual/06-envy.md)
7. [Chapter VII: The Sense of Sin / 第七章：罪恶感](./chapters_bilingual/07-the-sense-of-sin.md)
8. [Chapter VIII: Persecution Mania / 第八章：迫害妄想](./chapters_bilingual/08-persecution-mania.md)
9. [Chapter IX: Fear of Public Opinion / 第九章：畏惧舆论](./chapters_bilingual/09-fear-of-public-opinion.md)

### Part II: Causes of Happiness / 第二编：幸福的原因

10. [Chapter X: Is Happiness Still Possible? / 第十章：幸福是否仍有可能？](./chapters_bilingual/10-is-happiness-still-possible.md)
11. [Chapter XI: Zest / 第十一章：兴致](./chapters_bilingual/11-zest.md)
12. [Chapter XII: Affection / 第十二章：爱与温情](./chapters_bilingual/12-affection.md)
13. [Chapter XIII: The Family / 第十三章：家庭](./chapters_bilingual/13-the-family.md)
14. [Chapter XIV: Work / 第十四章：工作](./chapters_bilingual/14-work.md)
15. [Chapter XV: Impersonal Interests / 第十五章：非个人的兴趣](./chapters_bilingual/15-impersonal-interests.md)
16. [Chapter XVI: Effort and Resignation / 第十六章：努力与达观](./chapters_bilingual/16-effort-and-resignation.md)
17. [Chapter XVII: The Happy Man / 第十七章：幸福的人](./chapters_bilingual/17-the-happy-man.md)

---

## 目录说明

- `The-Conquest-of-Happiness-Bilingual.md`：全书单文件完整中英对照 Markdown 版（含目录、编章标题与全局唯一脚注）
- `The-Conquest-of-Happiness-Bilingual.adoc`：全书单文件完整中英对照 AsciiDoc 版（`:doctype: book`，原生 `[verse]` 诗体块与 `footnote:` 内联脚注）
- `book.adoc`：AsciiDoc 模块化主控文件，通过 `include::` 组装 `chapters_adoc/` 下全部分章
- `dist/`：面向移动阅读器的预编译交付资产（`book.json`、单文件 `.html`、标准 `.epub`）
- `scripts/`：阅读器资产构建脚本（`build_reader_assets.py`）
- `chapters_bilingual/`：按章节拆分的中英文对照 Markdown 文件（`00`–`17`）
- `chapters_adoc/`：按章节拆分的中英文对照 AsciiDoc 文件（`00`–`17`）
- `chapters_en/`：OCR 提取并分章清洗后的英文底稿（含原书页码定位标记）
- `source/`：原版扫描件 PDF（`2015.222834.The-Conquest.pdf`）
- `TRANSLATION_BIBLE.md`：全书统一术语表、专有名词表与译文风格规范
