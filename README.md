<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-name-dark.svg"><img src="assets/hero-name.svg" width="100%" alt="Akshay Sharma, Lead Member of Technical Staff at Salesforce, IEEE Senior Member"></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero.svg" width="100%" alt="Akshay Sharma. When an AI agent changes your data, prove the change was right."></picture>
</p>

<p align="center">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img src="assets/stats.svg" width="100%" alt="15+ years in data engineering, 2 tools published on PyPI, 4 papers published or accepted, IEEE Senior Member"></picture>
</p>

<p align="center">
  <a href="https://akshaysharma1088.github.io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-website-dark.svg"><img src="assets/btn-website.svg" alt="Website" height="44"></picture></a>
  <a href="https://www.linkedin.com/in/akshay-sharma-1088/"><img src="assets/btn-linkedin.svg" alt="LinkedIn" height="44"></a>
  <a href="https://scholar.google.com/citations?hl=en&user=r3B6c_UAAAAJ"><img src="assets/btn-scholar.svg" alt="Google Scholar" height="44"></a>
  <a href="https://orcid.org/0009-0009-5718-2187"><img src="assets/btn-orcid.svg" alt="ORCID" height="44"></a>
  <a href="https://sessionize.com/akshaysharma10/"><img src="assets/btn-sessionize.svg" alt="Sessionize" height="44"></a>
</p>

I'm a Lead Member of Technical Staff at Salesforce, working on customer data graphs. Before that I
spent 15+ years building data platforms in banking, retail and healthcare, including principal data
engineering roles at Discover Financial Services and Capital One. I'm an IEEE Senior Member and an
IET Member, based near Chicago.

The question behind most of my work: **when an AI agent changes production data, how do you know
the change was right?** A green job and passing tests are not proof. I study that question, publish
on it, and build open-source tools for it.

## Open source

<a href="https://github.com/akshaysharma1088/dataranger"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/akshaysharma1088/akshaysharma1088/main/stats/ecosystem_badge.json&style=flat-square" alt="Downloads of DataRanger and pipeverify"/></a>
<a href="https://www.bestpractices.dev/projects/16714"><img src="https://www.bestpractices.dev/projects/16714/badge" alt="OpenSSF Best Practices"/></a>

<a href="https://github.com/akshaysharma1088/dataranger"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/proj-dataranger-dark.svg"><img src="assets/proj-dataranger.svg" width="100%" alt="DataRanger: fixes only what it can prove"></picture></a>

**[DataRanger](https://github.com/akshaysharma1088/dataranger)** patrols your tables after data lands, finds what broke, and applies a fix only when it reconciles with the source system's own totals. Everything else goes to a person, with the evidence. Works with Snowflake, dbt, DuckDB, Postgres, a GitHub Action and MCP. <a href="https://pypi.org/project/dataranger/"><img src="https://img.shields.io/pypi/v/dataranger?style=flat-square&label=pypi" alt="PyPI" align="absmiddle"/></a>

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/akshaysharma1088/pipeverify"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/proj-pipeverify-dark.svg"><img src="assets/proj-pipeverify.svg" width="100%" alt="pipeverify"></picture></a>
<p><b><a href="https://github.com/akshaysharma1088/pipeverify">pipeverify</a></b><br>
Checks a pipeline change before it merges. Compares a table before and after the change, and against its raw source, and returns pass, review or block.<br>
<a href="https://pypi.org/project/pipeverify/"><img src="https://img.shields.io/pypi/v/pipeverify?style=flat-square&label=pypi" alt="PyPI"/></a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/akshaysharma1088/dbt-dataranger"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/proj-dbt-dataranger-dark.svg"><img src="assets/proj-dbt-dataranger.svg" width="100%" alt="dbt-dataranger"></picture></a>
<p><b><a href="https://github.com/akshaysharma1088/dbt-dataranger">dbt-dataranger</a></b><br>
A dbt package that reconciles a model with the raw table it was built from, day by day. Catches a join that fans out or a unit change while every dbt test stays green.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/akshaysharma1088/pipemend"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/proj-pipemend-dark.svg"><img src="assets/proj-pipemend.svg" width="100%" alt="PipeMend"></picture></a>
<p><b><a href="https://github.com/akshaysharma1088/pipemend">PipeMend</a></b><br>
A benchmark of 64 broken pipelines repaired by LLM agents. Production-style monitors approved every harmful fix the agents made.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/akshaysharma1088/etl-transbench"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/proj-etl-transbench-dark.svg"><img src="assets/proj-etl-transbench.svg" width="100%" alt="ETL-TransBench"></picture></a>
<p><b><a href="https://github.com/akshaysharma1088/etl-transbench">ETL-TransBench</a></b><br>
A benchmark and agentic framework for translating legacy ETL into modern dataflows, with executable checks for each task.</p>
</td>
</tr>
</table>

## Research

<table>
<tr>
<td width="50%" valign="top">
<a href="https://doi.org/10.1049/sfw2/4364820"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/paper-iet-dark.svg"><img src="assets/paper-iet.svg" width="100%" alt="Domain-Driven Data and AI Platforms, IET Software 2026, published"></picture></a>
<p><b><a href="https://doi.org/10.1049/sfw2/4364820">Domain-Driven Data and AI Platforms</a></b><br><i>IET Software</i>, 2026</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/akshaysharma1088/governed-kg-retrieval"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/paper-ccwc-dark.svg"><img src="assets/paper-ccwc.svg" width="100%" alt="Bounded Contexts or Graph Communities, IEEE CCWC 2027, accepted"></picture></a>
<p><b><a href="https://github.com/akshaysharma1088/governed-kg-retrieval">Bounded Contexts or Graph Communities? Partitioning Enterprise Knowledge Graphs for Governed Retrieval</a></b><br><i>IEEE CCWC 2027</i> (code linked)</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://doi.org/10.1007/s44163-026-02957-8"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/paper-discover-dark.svg"><img src="assets/paper-discover.svg" width="100%" alt="Responsible credit line increase, Discover Artificial Intelligence 2026, published"></picture></a>
<p><b><a href="https://doi.org/10.1007/s44163-026-02957-8">Responsible credit line increase using fairness aware, explainable and governed machine learning</a></b><br><i>Discover Artificial Intelligence</i> (Springer Nature), 2026</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/akshaysharma1088/pipeverify"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/paper-taimma-dark.svg"><img src="assets/paper-taimma.svg" width="100%" alt="Green Jobs, Wrong Data, Springer TAIMMA 2027, accepted"></picture></a>
<p><b><a href="https://github.com/akshaysharma1088/pipeverify">Green Jobs, Wrong Data: Source-Grounded Verification of Data Pipeline Changes</a></b><br><i>Springer TAIMMA 2027</i> (code linked)</p>
</td>
</tr>
</table>

More research code: [fraudrag](https://github.com/akshaysharma1088/fraudrag) (knowledge-graph RAG for financial fraud) and [bird-dissatisfaction-research](https://github.com/akshaysharma1088/bird-dissatisfaction-research) (detecting customer dissatisfaction mid-conversation). Full list on [Google Scholar](https://scholar.google.com/citations?hl=en&user=r3B6c_UAAAAJ).

## Speaking

| When | Where | Talk |
| :--- | :--- | :--- |
| Jan 4, 2027 | IEEE CCWC 2027 | Paper presentation: *Bounded Contexts or Graph Communities? Partitioning Enterprise Knowledge Graphs for Governed Retrieval* |
| Feb 9, 2027 | IET AI Network webinar (online) | [*DataRanger: Building an AI Agent That Only Repairs Data It Can Prove*](https://events.theiet.org/events/dataranger-building-an-ai-agent-that-only-repairs-data-it-can-prove/) |
| March 2027 | Springer TAIMMA 2027 (online) | Invited keynote: *When AI Agents Touch Production Data: Lessons from Building and Verifying LLM-Driven Data Systems* |
| 2026 | Conf42 Chaos Engineering | *Your Monitors Approved Every Bad Fix: What Happened When AI Agents Repaired 64 Broken Pipelines* |

Earlier talks at Dreamforce, The Economist and a Snowflake workshop. Topics and bookings on [Sessionize](https://sessionize.com/akshaysharma10/).

## Writing

Ranked [#3 Top AI Writer on HackerNoon](https://hackernoon.com/c/ai/writers) (November 2026).

- [Your AI Agent Inherits Every Shortcut in Your Data Platform](https://www.oreilly.com/radar/your-ai-agent-inherits-every-shortcut-in-your-data-platform/) (O'Reilly Radar)
- [5 Lessons in AI Context Engineering: Why More Context Is Not Better](https://engineering.salesforce.com/5-lessons-in-ai-context-engineering-why-more-context-is-not-better/) (Salesforce Engineering Blog)
- [Three Selects and a Clone: Letting an Agent Repair a Snowflake Table Without Touching It](https://medium.com/snowflake/three-selects-and-a-clone-letting-an-agent-repair-a-snowflake-table-without-touching-it-4217b32773c5) (Snowflake Builders Blog)
- [Benchmarking Claude Haiku, Sonnet, and Opus on 64 Broken Data Pipelines](https://hackernoon.com/benchmarking-claude-haiku-sonnet-and-opus-on-64-broken-data-pipelines) (HackerNoon)
- [How to Evaluate Snowflake Cortex Embedding Models for Enterprise Search](https://hackernoon.com/how-to-evaluate-snowflake-cortex-embedding-models-for-enterprise-search) (HackerNoon)
- More on [DZone](https://dzone.com/users/5620337/akshaysharma1088.html), [HackerNoon](https://hackernoon.com/about/akshaysharma10) and [dev.to](https://dev.to/akshaysharma10)

## Reviewing and community

- Peer reviewer for *IEEE Access* and *IEEE IT Professional* (reviews recorded on [ORCID](https://orcid.org/0009-0009-5718-2187))
- Technical Program Committee, Springer TAIMMA 2027
- Hackathon judge (RevolutionUC, LA Hacks and others), and mentor at the USC AI Hackathon and CodePath

## Beyond engineering

Outside work, I travel with my family. We have visited all 64 US national parks: the original 63
by September 2026, finishing at Acadia, and the newest park a few weeks after it was designated.

<p align="center">
  <a href="https://www.linkedin.com/in/akshay-sharma-1088/">LinkedIn</a> ·
  <a href="https://akshaysharma1088.github.io">Website</a> ·
  <a href="https://sessionize.com/akshaysharma10/">Book a talk</a> ·
  <a href="https://scholar.google.com/citations?hl=en&user=r3B6c_UAAAAJ">Google Scholar</a>
  <br>
  <sub>Views here are my own.</sub>
</p>
