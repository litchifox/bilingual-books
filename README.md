# Bilingual Books / 经典名著中英文对照书库

A personal collection of publication-grade **1:1 English–Chinese bilingual books** in both **Markdown (`.md`)** and **AsciiDoc (`.adoc`)** formats, paired with original source editions and translation glossaries.

个人维护的**经典名著中英文对照书库**，提供严格 1:1 逐段对照的 **Markdown (`.md`)** 与 **AsciiDoc (`.adoc`)** 双格式版本，并附带原书底本与全书术语表。

> Built with the [bilingual-book-translation](https://github.com/litchifox/bilingual-book-translation) Agent Skill workflow (OCR extraction, line-gap auditing, Translation Bible standardization, parallel chapter proofreading/translation, and automated QA).

---

## Books / 收录书目

| Book / 书名 | Author / 作者 | Original Edition / 底本 | Formats / 格式 | Entry / 入口 |
| --- | --- | --- | --- | --- |
| *The Conquest of Happiness* / 《幸福之路》 | Bertrand Russell / 伯特兰·罗素 | George Allen & Unwin, 1932 (5th imp., 1st ed. 1930) | Markdown · AsciiDoc · Source PDF | [目录与阅读入口](./the-conquest-of-happiness/README.md) |

---

## Structure per Book / 单书目录规范

Each book lives in its own directory with a consistent layout:

```text
<book-slug>/
├── README.md                     # Book overview, chapter links, and statistics
├── TRANSLATION_BIBLE.md          # Unified terminology, proper nouns, and style guide
├── <Book>-Bilingual.md           # Standalone bilingual Markdown edition
├── <Book>-Bilingual.adoc         # Standalone bilingual AsciiDoc edition
├── book.adoc                     # Modular AsciiDoc master (include:: chapters_adoc/)
├── chapters_bilingual/           # Per-chapter bilingual Markdown files
├── chapters_adoc/                # Per-chapter bilingual AsciiDoc files
├── chapters_en/                  # Cleaned English source text with PDF page markers
└── source/                       # Original source PDF / edition
```
