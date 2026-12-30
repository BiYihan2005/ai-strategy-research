# AI 战略研究｜模型能力、成本与 AI4AI

[在线阅读](https://biyihan2005.github.io/ai-strategy-research/report/) · [能力与成本](https://biyihan2005.github.io/ai-strategy-research/report/#aa-cost) · [进展时间线](https://biyihan2005.github.io/ai-strategy-research/report/#progress) · [核查记录](data/)

**信息截至 2026 年 11 月 3 日**，其中股价截至 11 月 2 日收盘。

这份报告比较国内外大模型的能力、成本和资本格局，也关注 AI 参与研发（AI4AI）后，团队怎样判断模型确实改进了，又怎样把这些改进带到下一轮研发中。

以 2026 年 11 月 3 日的报告为例，能力与成本表有 **35 个配置，图中只有 33 个点**。Muse Wonder Full 缺少成本，K2 Think 找不到相同配置的当期数值。两行都留在表里供核对，画图时跳过。页面可下载成本、科研评测和进展时间线三份 CSV。

## 怎样核对一条分数

以 [科研评测](https://biyihan2005.github.io/ai-strategy-research/report/#science) 中的 Gemini 4 Argon (high) 为例。打开 [aa_verified.json](data/aa_verified.json)，在 `science.current.records` 中查找 `id = argon`。原始展示值为 `53%`，`precision_decimals` 为 0，页面用 `≈53%` 表示来源只给出整数。只有当来源真的给出一位小数时，才会显示 `53.3%` 这样的结果。

- **先核对日期。** 原稿包含 29 个配置，沿用 10 月 27 日 v5 发布材料的日期，截图本身没有独立时间戳。11 月 3 日的记录多了 4 个 Sol 和 2 个 Gemini 4 Carbon 推理档位。两次快照分开保存。
- **再核对配置。** 保留推理档位、Preview、日期后缀和 Default Fallback。Mistral Large 4 Preview 可在同名官方比较页补齐。K2 Horizon 与 K2 Think 不匹配，后者当期数值保留 `null`。
- **最后看来源。** 上述能力、成本和科研评测的外部证据限于 Artificial Analysis（AA）官方页面及其留存索引。旧版 v4.3.2 的部分记录来自搜索索引。动态链接会更新，历史截图和原始抓取文件未随仓库提供。

## 时间线与资本数据另有口径

| 数据 | 可以复核的内容 | 解读限制 |
| --- | --- | --- |
| [Progress Index](data/progress_verified.json) | 11 月 2 日的 BenchLeader 镜像收录 17 家机构、92 条分数。19 条发布日期另有 AA 页面佐证，5 条记录标有别名冲突。 | 分数全部来自镜像。阶梯线只显示样本中截至当日的最高分，不插值。发布日期有佐证也不意味着分数经过独立核验。 |
| [资本与市场](data/finance_verified.json) | 通过资料标题、链接、支持的事实及核查状态回查图表。 | 估值、公司融资和授信分别列示，逐项查看观察日期与限制。 |
| [AI4AI 与递归自我改进](https://biyihan2005.github.io/ai-strategy-research/report/#part2) | 点击公司卡片查看人工评级、理由和来源。 | 等级是我的研究判断，独立于模型的公开跑分。 |

## 从模型能力到利润

[产业格局与财务](https://biyihan2005.github.io/ai-strategy-research/report/#industry) 合并了 10 月 29 日早期版本 的四个闭环和三家厂商的财务比较。可切换六项指标、线性与对数刻度。条长随刻度变化，原币金额、汇率和财报链接保留在图旁。

[财务记录](data/finance_verified.json) 的 `deck_comparison` 列出早期版本新增数据和换算规则。重叠的数据复用 `chart_data` 中的中国厂商半年报与 Anthropic 季度记录。合并时按两版原稿核对了重叠数值，未重新审阅财报。

## 本地查看与更新

在仓库根目录运行 `python3 -m http.server 8000`，浏览器访问 [本地报告](http://localhost:8000/report/)。请保留 `assets/` 下的字体、图片与标识。页面使用内联脚本、SVG 图表和内嵌数据，无需后端服务或 API 密钥。GitHub Pages 从 `main` 分支根目录发布。

运行 `python3 report/scripts/check_report.py` 可检查数据文件与页面内嵌的五组图表数据是否一致。修改 JSON 后用 `python3 report/scripts/check_report.py --sync` 刷新内嵌数据，再核对页面正文、预填表格和图注。脚本只同步数据块。

[原版自检记录](data/verification.json) 包含 16 项检查和 1363 px、390 px 两种浏览器视口下的记录，覆盖标题与 ID、外部资源、弹窗和图表的键盘焦点等。真实触屏设备和物理打印机尚未测试。

## 许可

原创网页代码采用 [MIT License](../LICENSE)。第三方字体、品牌名称与标识、图片、引述及数据的权利和使用条件归相应权利人。参见 [Ma Shan Zheng 字体许可](assets/fontparts/LICENSE.txt)。

Yihan · 2026 年 11 月 3 日
