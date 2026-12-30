# AI 战略研究

三份根据公开资料做的行业研究，网页可以筛选、点开查看来源。

**[在线浏览](https://biyihan2005.github.io/ai-strategy-research/)**

| 作品 | 内容 | 信息截至 |
| --- | --- | --- |
| [行业报告](https://biyihan2005.github.io/ai-strategy-research/report/) | 国内外大模型的能力、成本和资本格局，AI 参与自身研发（AI4AI）的进展 | 2026-11-03 |
| [中国 NeoLab 榜单](https://biyihan2005.github.io/ai-strategy-research/neolab/) | 26 家中国研究型 AI 初创公司的估值、技术评分和融资情况 | 2026-12-02 |
| [中国 NeoLab 投资图谱](https://biyihan2005.github.io/ai-strategy-research/neolab/investment-map.html) | 4 家大模型公司、52 个投资方和 22 家 NeoLab 之间的投资关系 | 2026-12-04 |

## 文件

- [`report/`](report/)：行业报告的网页、图表数据和核对说明
- [`neolab/`](neolab/)：榜单与投资图谱的网页、公司数据、评分理由和数据字典

## 本地查看

```bash
python3 -m http.server 8000
```

然后打开 <http://localhost:8000/>。榜单和图谱要读取 JSON 数据，直接双击 HTML 文件打不开。

## 说明

内容是当时的研究快照，不会自动更新。评级和评分是个人研究判断，不构成投资建议。

原创代码采用 [MIT License](LICENSE)。引用的数据、第三方资料、字体、商标和图片归各自权利人所有。
