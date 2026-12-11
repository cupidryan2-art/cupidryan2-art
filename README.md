<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Cupid — Data Science @ Xiamen University · AI applications, data + agents" src="assets/banner-dark.svg" width="100%">
</picture>

<p align="center">
  <a href="https://cupid-blog.pages.dev/fall/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://readme-typing-svg.demolab.com?font=Martian+Mono&size=18&duration=3200&pause=1200&color=3FF0C4&center=true&vCenter=true&width=600&height=44&lines=Data+Science+undergrad+%40+Xiamen+University;Building+AI+applications+on+data+%2B+agents;Text-to-SQL+%C2%B7+evaluation+%C2%B7+MCP+tools;Fixing+bugs+in+open-source+data+tools">
      <source media="(prefers-color-scheme: light)" srcset="https://readme-typing-svg.demolab.com?font=Martian+Mono&size=18&duration=3200&pause=1200&color=0A22B0&center=true&vCenter=true&width=600&height=44&lines=Data+Science+undergrad+%40+Xiamen+University;Building+AI+applications+on+data+%2B+agents;Text-to-SQL+%C2%B7+evaluation+%C2%B7+MCP+tools;Fixing+bugs+in+open-source+data+tools">
      <img alt="Data Science undergrad @ Xiamen University · Building AI applications on data + agents · Text-to-SQL, evaluation, MCP tools · Fixing bugs in open-source data tools" src="https://readme-typing-svg.demolab.com?font=Martian+Mono&size=18&duration=3200&pause=1200&color=3FF0C4&center=true&vCenter=true&width=600&height=44&lines=Data+Science+undergrad+%40+Xiamen+University;Building+AI+applications+on+data+%2B+agents;Text-to-SQL+%C2%B7+evaluation+%C2%B7+MCP+tools;Fixing+bugs+in+open-source+data+tools">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://cupid-blog.pages.dev/fall/"><img alt="Website: cupid-blog.pages.dev" src="https://img.shields.io/badge/Website-cupid--blog.pages.dev-3FF0C4?style=for-the-badge&labelColor=02062B"></a>
  <a href="https://x.com/cupid1107"><img alt="X: @cupid1107" src="https://img.shields.io/badge/X-%40cupid1107-7F9BFF?style=for-the-badge&labelColor=02062B"></a>
  <a href="https://cupid-blog.pages.dev/feed.xml"><img alt="Blog feed (Atom)" src="https://img.shields.io/badge/Feed-Atom-FFB35C?style=for-the-badge&labelColor=02062B"></a>
  <!-- Add more when they are public, in the same style, e.g.
  <a href="https://www.linkedin.com/in/YOUR-ID/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-YOUR--ID-7F9BFF?style=for-the-badge&labelColor=02062B"></a>
  -->
</p>

<br>

### About

I'm **Cupid** (Ruijie Qiu), a data science undergraduate at Xiamen University.
I build AI applications where data meets agents: text-to-SQL over DuckDB, MCP tools, and LLM pipelines that come with an evaluation, not just a demo.
I also send fixes upstream to the data tools I use — deer-flow, datasette, sqlite-utils, narwhals.
I write (mostly in Chinese) at [**Qlog**](https://cupid-blog.pages.dev/fall/): paper notes, interview write-ups and essays.

### Tech stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stack-light.svg">
  <img alt="Python, SQL, DuckDB, pandas, TypeScript, React, Git, MCP, Claude, DeepSeek" src="assets/stack-dark.svg" width="464">
</picture>

### Featured projects

| Project | What it is |
| :-- | :-- |
| [**olist‑text2sql**](https://github.com/cupidryan2-art/olist-text2sql) | Text-to-SQL over DuckDB with a bilingual benchmark: schema documentation lifts execution accuracy from 56.7% to 95.0% on the held-out test set; also ships a Streamlit app and an MCP server.<br><sub>Python · DuckDB · MCP</sub> |
| [**producthunt‑daily**](https://github.com/cupidryan2-art/producthunt-daily) | Every Monday, fetches Product Hunt's weekly top 10 and has DeepSeek write beginner-friendly Chinese explainers, checked automatically before they are published.<br><sub>Python · DeepSeek · GitHub Actions</sub> |
| [**darts‑travel‑china**](https://github.com/cupidryan2-art/darts-travel-china) | A 3D dart game: swipe up, hit a city on the map of China, and that is your next trip — [play it](https://cupidryan2-art.github.io/darts-travel-china/).<br><sub>TypeScript · Three.js · d3-geo</sub> |

### Open source

Pull requests and issues I've opened in other people's repositories (updated daily).

<!-- OSS:START -->
**Merged**

- [**bytedance/deer-flow**](https://github.com/bytedance/deer-flow) · fix(data-analysis): explain non-UTF-8 CSV import failures [#9076](https://github.com/bytedance/deer-flow/pull/9076)
- [**bytedance/deer-flow**](https://github.com/bytedance/deer-flow) · fix(data-analysis): convert nested values in JSON exports [#9098](https://github.com/bytedance/deer-flow/pull/9098)
- [**bytedance/deer-flow**](https://github.com/bytedance/deer-flow) · fix(data-analysis): export DECIMAL results as JSON numbers [#9087](https://github.com/bytedance/deer-flow/pull/9087)

**In review**

- [**PrefectHQ/fastmcp**](https://github.com/PrefectHQ/fastmcp) · `fastmcp install` ignores `project`, `requirements`, `editable` and `python` from fastmcp.json (only `dependencies` is used) [#7248](https://github.com/PrefectHQ/fastmcp/issues/7248) <sub>issue</sub>
- [**simonw/sqlite-utils**](https://github.com/simonw/sqlite-utils) · Guard transform against mixed-case foreign key targets [#1038](https://github.com/simonw/sqlite-utils/pull/1038) <sub>PR</sub>
- [**simonw/sqlite-utils**](https://github.com/simonw/sqlite-utils) · Table.transform can delete child rows when a foreign key spells the parent name differently [#1037](https://github.com/simonw/sqlite-utils/issues/1037) <sub>issue</sub>
- [**simonw/datasette**](https://github.com/simonw/datasette) · Return HTTP 400 for invalid \_json\_infinity values [#3210](https://github.com/simonw/datasette/pull/3210) <sub>PR</sub>
- [**simonw/datasette**](https://github.com/simonw/datasette) · Invalid \_json\_infinity returns HTTP 500 from JSON endpoints [#3209](https://github.com/simonw/datasette/issues/3209) <sub>issue</sub>
- [**narwhals-dev/narwhals**](https://github.com/narwhals-dev/narwhals) · fix: preserve PyArrow struct columns for zero or one row [#4323](https://github.com/narwhals-dev/narwhals/pull/4323) <sub>PR</sub>
- [**narwhals-dev/narwhals**](https://github.com/narwhals-dev/narwhals) · \[Bug\]: PyArrow nw.struct fails on empty and single-row tables [#4322](https://github.com/narwhals-dev/narwhals/issues/4322) <sub>issue</sub>
- [**bytedance/deer-flow**](https://github.com/bytedance/deer-flow) · fix(agents): keep the system prompt stable across tool calls [#9171](https://github.com/bytedance/deer-flow/pull/9171) <sub>PR</sub>
- [**bytedance/deer-flow**](https://github.com/bytedance/deer-flow) · \[bug\] Claude Sonnet 5.5: run fails after first tool call because the system prompt changes mid-turn [#9170](https://github.com/bytedance/deer-flow/issues/9170) <sub>issue</sub>
<!-- OSS:END -->

### Latest posts

From [Qlog](https://cupid-blog.pages.dev/fall/) (updated daily from its [feed](https://cupid-blog.pages.dev/feed.xml)).

<!-- POSTS:START -->
- `2026-12-08` [红海无限笔面面经](https://cupid-blog.pages.dev/posts/%E7%BA%A2%E6%B5%B7%E6%97%A0%E9%99%90%E7%AC%94%E9%9D%A2%E9%9D%A2%E7%BB%8F/)
- `2026-12-05` [两阶段技术供需匹配方法 阅读笔记](https://cupid-blog.pages.dev/posts/%E4%B8%A4%E9%98%B6%E6%AE%B5%E6%8A%80%E6%9C%AF%E4%BE%9B%E9%9C%80%E5%8C%B9%E9%85%8D/)
- `2026-12-04` [随笔｜雨](https://cupid-blog.pages.dev/posts/%E9%9A%8F%E7%AC%94-%E9%9B%A8/)
- `2026-04-06` [Attention is all you need 阅读笔记](https://cupid-blog.pages.dev/posts/%E8%AE%BA%E6%96%87/)
- `2026-03-31` [春华](https://cupid-blog.pages.dev/posts/%E6%98%A5%E5%8D%8E/)
<!-- POSTS:END -->

### GitHub

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/stats-light.svg">
  <img alt="GitHub stats: public repositories, stars, pull requests, merged upstream pull requests, issues and top languages" src="assets/stats-dark.svg" width="600">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/cupidryan2-art/cupidryan2-art/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/cupidryan2-art/cupidryan2-art/output/snake-light.svg">
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/cupidryan2-art/cupidryan2-art/output/snake-dark.svg" width="100%">
</picture>

<p align="center"><sub>Sections above refresh once a day via <a href=".github/workflows">GitHub Actions</a>.</sub></p>
