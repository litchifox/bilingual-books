# 《幸福之路》（*The Conquest of Happiness*）翻译圣经 / Translation Bible

> 本文件为全书 17 章中英文对照精译项目的统一规范。所有章节在英文精校、中文翻译与审校润色时须严格遵守本指南。

---

## 一、全书基本信息与结构

- **书名**：*The Conquest of Happiness* / 《幸福之路》
- **作者**：Bertrand Russell / 伯特兰·罗素
- **底本**：London: George Allen & Unwin Ltd，1930 年 10 月首版，1932 年 11 月第 5 次印刷版（对应原始扫描件 `2015.222834.The-Conquest.pdf`）。
- **两编结构与各章定名**：
  - **Part I: Causes of Unhappiness / 第一编：不幸福的原因**
    - Chapter I: What Makes People Unhappy? / 第一章：什么使人不幸福？
    - Chapter II: Byronic Unhappiness / 第二章：拜伦式的不幸
    - Chapter III: Competition / 第三章：竞争
    - Chapter IV: Boredom and Excitement / 第四章：无聊与刺激
    - Chapter V: Fatigue / 第五章：疲劳
    - Chapter VI: Envy / 第六章：嫉妒
    - Chapter VII: The Sense of Sin / 第七章：罪恶感
    - Chapter VIII: Persecution Mania / 第八章：迫害妄想
    - Chapter IX: Fear of Public Opinion / 第九章：畏惧舆论
  - **Part II: Causes of Happiness / 第二编：幸福的原因**
    - Chapter X: Is Happiness Still Possible? / 第十章：幸福是否仍有可能？
    - Chapter XI: Zest / 第十一章：兴致
    - Chapter XII: Affection / 第十二章：爱与温情
    - Chapter XIII: The Family / 第十三章：家庭
    - Chapter XIV: Work / 第十四章：工作
    - Chapter XV: Impersonal Interests / 第十五章：非个人的兴趣
    - Chapter XVI: Effort and Resignation / 第十六章：努力与达观
    - Chapter XVII: The Happy Man / 第十七章：幸福的人

---

## 二、英文原文精校规范

1. **忠于 1932 年原版底本**：
   - 保留原书 1930 年代英式拼写（如 `behaviour`, `honours`, `scepticism`, `mediaeval`, `civilization`, `psycho-analysis`, `to-day`, `week-end`, `fulfil`），切勿擅自改为美式拼写或现代改写。
2. **必须修复的 OCR 瑕疵**：
   - 章首小型大写字母误识（如 `Ir you` → `If you`，`NExT` → `Next`，首词全大写恢复为正常首字母大写如 `ANIMALS` → `Animals`）。
   - 字符混淆（如 `1` 误代 `I`，`sc` 误代 `so`，`dirccted` 误代 `directed`，`mysticat` 误代 `mystical`，`boundlesss` 误代 `boundless`，尾引号乱码如 `energiesại` → `energies."`）。
   - 标点规范：英文破折号由 `-` 恢复为全角英文破折号 `—`（前后不留空格，如 `psychology—which`）；修复未闭合的引号；还原英文书名、外文词（如 *Liaisons Dangereuses*, *Massemensch*, *ennui*, *homo sapiens*）和诗歌引文的斜体。
   - 错误断词连字符修复（如 `ex-pected` → `expected`），同时保留真正的复合词连字符（如 `self-absorption`, `week-end`, `psycho-analysis`）。
   - 遇到任何拿不准的疑难词、残损字、外文或诗句，**必须调用 `read_file` 查看注释中标注的对应 `pdf` 页原图**以 100% 核实。
3. **段落完整性**：
   - 绝不漏段、漏句、漏脚注；不无故合并或拆分原书自然段（除非某段原是被 OCR 误断的跨页/脚注间同一自然段，则应先合并回完整原段再对照翻译）。

---

## 三、中文译文风格指南

1. **基调与文风**：
   - 典雅晓畅、理性从容的现代汉语书面语。
   - 精准还原罗素散文标志性的**明晰思辨、冷峻幽默、机智反讽与举重若轻的说理节奏**。
2. **去“翻译腔”原则**：
   - 遇到英文长难句与多层定语从句时，按中文意合与流水句习惯自然拆解重组，保持逻辑严密且读来顺畅。
   - 避免生硬堆砌“的……的……”、滥用被动语态“被……”及欧化连接词。
3. **人称与称谓**：
   - 忠实保留作者第一人称 `I`（我）、第二人称 `you`（你）与泛指 `one`（人 / 一个人 / 人们）的切换。
   - 罗素沿用当时英语习惯以 `man / he` 泛指人类或个体，翻译时依语境自然译为“人 / 一个人 / 世人 / 男子 / 他”，避免机械死板。
4. **中文标点规范**：
   - 使用全角中文标点（`，。；：？！“”‘’《》——`），英文/外文书名译为中文时使用书名号《》，人名间隔号用 `·`（如 `伯特兰·罗素`）。
   - 重要或生僻书名、法/德文词首次出现可在译文后用括号附原文，如《群众与人》（*Massemensch*）。

---

## 四、中英文对照 Markdown 格式规范

1. **标题**：
   ```markdown
   # Chapter I: What Makes People Unhappy? / 第一章：什么使人不幸福？
   ```
2. **正文逐段 1:1 对照**：
   - 每个自然段先以 Markdown 引用块 `>` 呈现精校后的英文原文，空一行后呈现对应中文译段，段落之间空一行。
   - 示例：
     ```markdown
     > Animals are happy so long as they have health and enough to eat. Human beings, one feels, ought to be, but in the modern world they are not, at least in a great majority of cases.

     动物只要身体健康、食物充足，便会感到幸福。人觉得自己理应如此，然而在现代世界里，至少就绝大多数人而言，情况并非如此。
     ```
3. **独立引诗与《圣经》/散文引文块**：
   - 英文诗行放在引用块 `>` 中，使用斜体并在非末行末尾加两个空格（强制 Markdown 换行）；紧接着空一行输出中文译诗（同样在非末行末尾加两个空格保持诗行分行）。
   - 若诗句后紧接小写续句（如 `says Blake.`），可保留为独立自然段或与前引诗清晰呼应，保持原书节奏且中英一一对应。
4. **脚注**：
   - 使用标准 Markdown 脚注语法 `[^1]`，在章节末尾 `---` 分隔线后列出脚注，英文原注与中文译注并列。
   - 示例：
     ```markdown
     ---

     [^1]: *Ecclesiastes* was not, of course, really written by Solomon, but it is convenient to allude to the author by this name. / 《传道书》当然并非真正出于所罗门之手，但用这个名字指称其作者颇为方便。
     ```
5. **洁净输出**：
   - 最终的 `chapters_bilingual/*.md` 文件中**不要保留**中间 HTML 注释（如 `<!-- block:1 ... -->`），保持文档纯粹美观，便于阅读与后续转换。

---

## 五、核心术语统一译名表

| 英文原词 | 统一中文译名 | 备注 / 语境说明 |
| --- | --- | --- |
| happiness / unhappiness | 幸福 / 不幸福（或“不幸”） | 形容具体状态多用“不幸福”，作抽象概念或标题如 Byronic Unhappiness 用“不幸” |
| zest | 兴致 | 罗素核心概念，兼具生活热情与“好胃口”般的生命活力 |
| affection | 爱与温情 / 爱意 / 关爱 | 标题用“爱与温情”，正文按语境译为“爱意 / 关爱 / 温情 / 情爱” |
| resignation | 达观 | 罗素指理性面对不可避免之事的豁达与顺应，区别于消极屈服 |
| impersonal interests | 非个人的兴趣 | 超脱个人利害得失的客观兴趣 |
| external / objective interests | 外部兴趣 / 客观兴趣 | 与“沉溺于自我”相对 |
| sense of sin / consciousness of sin | 罪恶感 | 第七章核心主题 |
| persecution mania | 迫害妄想 | 第八章核心主题 |
| fear of public opinion | 畏惧舆论 | 第九章核心主题 |
| boredom / ennui | 无聊 / 倦怠 | `boredom` 译“无聊”，法文词 `ennui` 译“倦怠” |
| excitement | 刺激 / 兴奋 | 第四章与“无聊”对举时译“刺激” |
| fatigue (physical / nervous / emotional) | 疲劳（体力疲劳 / 神经疲劳 / 情绪疲劳） | 第五章核心主题 |
| envy | 嫉妒 | 第六章核心主题 |
| competition | 竞争 | 第三章核心主题 |
| self-absorption | 沉溺于自我 / 自我沉溺 | 核心心理病灶 |
| self-centred passions | 以自我为中心的激情 | 末章核心概念 |
| narcissism / narcissist | 自恋 / 自恋者 | |
| megalomania / megalomaniac | 狂妄自大 / 狂妄自大者（权力狂） | |
| psycho-analysis / psycho-analyst | 精神分析 / 精神分析学家 | |
| the unconscious | 无意识 | 勿译作“潜意识”以保持精神分析规范统一 |
| repression | 压抑 | 政治语境可译“镇压/压制”，心理语境译“压抑” |
| Oedipus complex | 俄狄浦斯情结 | 首次可酌情保留自然理解 |
| sense of proportion | 分寸感 / 轻重之感 | |
| hedonism / hedonist | 享乐主义 / 享乐主义者 | |
| Puritan / Puritanism | 清教徒 / 清教主义 | |
| Stoics | 斯多葛学派 | |
| Victorian(s) | 维多利亚时代（的人） | |
| the War | 大战（指第一次世界大战） | 1930 年语境下的“the War” |
| common sense | 常识 | |
| the golden mean | 中庸之道 | |
| herd / fear of the herd | 群体 / 对群体的畏惧 | |
| acquiescence | 坦然顺受 / 顺从 | |
| well-directed effort | 方向得当的努力 | |
| self-denial / self-abnegation | 自我克制 / 自我否定 | |
| gormandizer | 饕餮之徒 / 贪吃者 | 第十一章比喻 |
| introvert | 内向者 | |
| birth-rate | 出生率 | |

---

## 六、专有名词、人名与作品名统一译名表

| 英文 | 统一中文译名 |
| --- | --- |
| Bertrand Russell | 伯特兰·罗素 |
| Walt Whitman | 沃尔特·惠特曼 |
| William Blake | 威廉·布莱克 |
| Lord Byron | 拜伦 |
| Joseph Wood Krutch | 约瑟夫·伍德·克鲁奇 |
| *The Modern Temper* | 《现代气质》 |
| *Ecclesiastes* | 《传道书》 |
| Solomon | 所罗门 |
| *Liaisons Dangereuses* | 《危险的关系》 |
| Roger Bacon | 罗吉尔·培根 |
| G. G. Coulton, *From St. Francis to Dante* | 库尔顿《从圣方济各到但丁》 |
| Robert Browning | 罗伯特·勃朗宁 |
| *Aurora Leigh* | 《奥罗拉·利》 |
| Edward FitzGerald | 菲茨杰拉德 |
| Henrik Ibsen / *Ghosts* | 易卜生 / 《群鬼》 |
| William Shakespeare / *King Lear* | 莎士比亚 / 《李尔王》 |
| Ernst Toller / *Massemensch* (*Masses and Man*) | 恩斯特·托勒 / 《群众与人》 |
| Vera Meynell | 维拉·梅内尔 |
| Percy Bysshe Shelley / *The Cloud* | 雪莱 / 《云》 |
| Walter Savage Landor | 兰多 |
| William Wordsworth | 华兹华斯 |
| Emily and Charlotte Brontë | 艾米莉·勃朗特与夏洛蒂·勃朗特 |
| Madame Roland | 罗兰夫人 |
| Jean Aylin / *Retreat from Parenthood* | 让·艾琳 / 《逃离为人父母》 |
| Baruch Spinoza | 斯宾诺莎 |
| Michelangelo (Michael Angelo) | 米开朗琪罗 |
| Lenin | 列宁 |
| Napoleon | 拿破仑 |
| Alexander the Great | 亚历山大大帝 |
| Voltaire | 伏尔泰 |
| Darwin / Huxley | 达尔文 / 赫胥黎 |
| Aristotle / Seneca / Tully / Avicenna / Alfarabius / Plato / Socrates | 亚里士多德 / 塞涅卡 / 西塞罗（塔利） / 阿维森纳 / 法拉比 / 柏拉图 / 苏格拉底 |
