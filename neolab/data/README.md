# NeoLab v1 数据字典

榜单和投资图谱来自两份独立快照。公司通过 `id` 关联，不能用数组下标、显示名或估值直接合并。所有文件均为 UTF-8 JSON，数组保留原页面顺序。

| 文件 | 结构 | 主要用途 |
| --- | --- | --- |
| [companies.json](companies.json) | 26 个对象的数组 | 公司资料、融资、分数、来源 |
| [scoring.json](scoring.json) | 以公司 ID 为键的对象 | 每一项的打分理由 |
| [meta.json](meta.json) | 对象 | 日期、汇率、纳入标准、分档与口径 |
| [references.json](references.json) | 对象 | 榜单的资方统计、模型、AI4AI、参照和观察名单 |
| [investments.json](investments.json) | 153 个对象的数组 | 图谱中的有向关系、交易描述与出处 |
| [nodes.json](nodes.json) | 78 个对象的数组 | 图谱的 4 家大模型公司、52 个投资方、22 家 NeoLab |
| [logos.json](logos.json) | 以节点 ID 为键的对象 | 原页面的图标数据，单独存放以减小分析文件体积 |

## 读一家公司

```python
# 从仓库根目录运行
import json
from pathlib import Path

def read(name):
    return json.loads(Path("data", name + ".json").read_text(encoding="utf-8"))

company = next(c for c in read("companies") if c["id"] == "unipat")
reasons = read("scoring")[company["id"]]
for dimension in read("meta")["rubric"]:
    key = dimension["k"]
    print(dimension["name"], company["tech"][key], reasons[key])
print([e["source"] for e in read("investments") if e["target"] == company["id"]])
```

### 公司、评分与证据

| 字段 | 含义 |
| --- | --- |
| `id`, `cn`, `en`, `track` | 标识、主显示名、英文名、赛道 ID。赛道见 `meta.tracks` |
| `city`, `district`, `founded` | 城市、可选区县、成立时间。仅给年份时保留年份，网页按成立时间排序时以当年 6 月作为排序键 |
| `founders`, `bg`, `lineage`, `tags` | 创始人、背景、教育或任职机构、标签 |
| `plain`, `hook`, `what`, `known`, `latest` | 通俗说明、亮点、主要工作、代表经历或成果、快照时的动态 |
| `sources` | 一组 `[标题, URL]`，可与公司动态、判定和评分理由交叉核对 |
| `verdict`, `reason` | NeoLab 判定与理由。四档定义见 `meta.verdicts`，主表只出现前三档 |
| `val`, `valText`, `valDate`, `valStatus` | 估值排序参考值（百万美元）、显示原文、估值月份、可信度。未披露估值为 `null`，日期可为空字符串，状态为“未披露” |
| `valFloor`, `isNewVal` | 可选下限标记、是否有新估值的原始标记。下限只可当作门槛或边界 |
| `fundText`, `fundShort`, `fundEst` | 累计融资原文、简写、排序用粗估值（百万美元）。原表在未披露时也可能填 0 或其他占位数，披露情况以文字为准 |
| `investors` | 榜单口径的 `[资方名称, 领投标记]`，1 表示标领投，0 表示未标。与独立图谱的覆盖面不同 |
| `tech.t`, `tech.o`, `tech.r` | 团队、公开产出、路线。满分依次为 25、35、25，理由在 `scoring[公司ID]` 的同名键下 |
| `tech.s` | 旧版资源分。与 `scoring` 中的 `s` 说明一并保留，当前计算排除这项 |
| `tech.grade`, `tech.best`, `tech.rsi`, `tech.target` | A–D 证据等级、代表产出、自我改进层级、改进对象。空字符串或“未公开”不能推作 L1 |
| `total`, `rank`, `techRank` | 三项和乘 100 除以 85 后四舍五入、原榜顺序、技术分名次。技术同分并列，展示时按原榜顺序打破平局 |

### 方法与参照

- `meta` 的 `title`、`version`、`published`、`displayDate` 分别给出标题、版本、发布日期与页面标示日。发布日期和页面标示日均为 2026-12-02，内嵌元数据另记 `asof = 2026-12-01`，按原值保留。`changelog` 保存调整记录，`itjuzi` 保留行业统计摘记。
- `inclusion` 存放筛选规则和例外，`verdicts` 是判定四档。`camps`、`tracks`、`investorTypes` 分别定义三大方向、六个赛道和资方类型。
- `rubric` 的 `k/name/max/ask/bands` 给出评分键、名称、满分、判断问题与分档标准。`grades` 说明产出证据等级。`rsi.levels` 与 `rsi.reference` 保留原榜的五级定义和参考链接。
- `fx` 与 `valuation` 保存汇率文字、日期、人民币兑每美元数值、五档估值说明和折算规则。
- `references` 的 `investorType` 按资方名查类型，`invStats` 是榜单统计快照，含 `name/type`、参投家数 `neo/llm`、领投数 `lead` 和对应的 `neoList/llmList` ID 数组。`llm` 是榜单的六家大模型公司参照，`bigtech` 为大厂笔记，`watch` 是观察名单。
- `ai4ai` 含列名 `cols`、公司行 `rows`、参照行 `refs`。单元格 `cells` 中 `v=y` 代表公开成果、`v=p` 代表自述或规划，附注与出处见 `note/facts/label/url`。`openModels` 以公司 ID 对应模型名称、规格、说明、事实与链接。

## 读一条投资关系

`source` → `target` 对应 `nodes` 中的两个 ID。部分出资方自身也是大模型公司。每对 ID 只保留一条连线，可能涉及多轮融资或间接出资。153 条关系不能当作 153 次融资。

| 字段 | 含义 |
| --- | --- |
| `detail` | 原交易描述，保留时点、交易载体、多轮、持股及其他限定 |
| `sourceName`, `url`, `sources` | 主要来源名、网址和可选的补充 `[标题, URL]` 清单 |
| `status` | 原图的 2 条 `pending` 为拟投资，显示虚线。另有 65 条 `reported`，86 条无此字段。缺失不代表已确认交割 |
| `terms` | 从 `detail` 摘录的轮次、金额索引。126 条关系有可提取信息，其他保留空数组。一个轮次可同时记录出资与整轮金额 |
| `terms[].round` | 来源指明的轮次、阶段、交易类型或时间线索。没有可用信息时为 `null` |
| `terms[].amount`, `currency`, `scope` | 金额原文、USD 或 CNY、金额对应的范围。保留“约”“超”“数千万”等限定，未披露时均为 `null` |

同一轮融资的整轮金额可能出现在多条关系中。请用 `scope` 区分单个投资方出资、整轮、跨轮合计、拟融资、老股受让、基石认购等，再核对 `detail`。直接累加会重复计数。

节点以 `id/type/name` 标识，类型为 `model`、`capital` 或 `lab`。`about/alias/en/track/city/founders` 是简介、检索名和公司资料。`url/website/sourceName/sources/logoSource` 记录官网或信息及标识来源。`outside` 收录部分公司详情中的其他投资方，不计入 153 条连线。`x/y/r/lines/mark` 是位置、半径、分行标签和备用简称。`logos` 保留原有图片数据 URI，缺图时回退到简称。

图谱的 `rank/value/valueLabel/valuationDate/valuationNote` 按图谱口径记录名次、估值（亿美元）、原文、时间及补充说明。图谱保留投前、投后、拟融资报价等差别。例如 UniPat AI 在图谱记投前 25 亿美元，榜单记约 28 亿美元投后并标“口径不一”。`meta.investmentCheckedThrough` 为 2026-12-04，原图范围说明 `investmentNote` 提到 25 家，和当前主榜 26 家有出入。实际有边的 NeoLab 为 22 家。

## 更新与校验

执行 `python3 tests/test_snapshot.py` 检查 v1 数量、ID 关联、三项折算、名次、连线及金额原文。该检查不访问外部来源。更新快照时还须复核文案、手工汇总和静态 SVG（城市沙盘、估值散点与人才谱系），它们不会随 JSON 自动重算。
