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

<table>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/talk-ccwc-dark.svg"><img src="assets/talk-ccwc.svg" width="100%" alt="IEEE CCWC 2027, January 4, paper presentation"></picture>
<p><b>Bounded Contexts or Graph Communities? Partitioning Enterprise Knowledge Graphs for Governed Retrieval</b></p>
</td>
<td width="50%" valign="top">
<a href="https://events.theiet.org/events/dataranger-building-an-ai-agent-that-only-repairs-data-it-can-prove/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/talk-iet-dark.svg"><img src="assets/talk-iet.svg" width="100%" alt="IET AI Network webinar, February 9, 2027"></picture></a>
<p><b><a href="https://events.theiet.org/events/dataranger-building-an-ai-agent-that-only-repairs-data-it-can-prove/">DataRanger: Building an AI Agent That Only Repairs Data It Can Prove</a></b></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/talk-taimma-dark.svg"><img src="assets/talk-taimma.svg" width="100%" alt="Springer TAIMMA 2027, March, invited keynote"></picture>
<p><b>When AI Agents Touch Production Data: Lessons from Building and Verifying LLM-Driven Data Systems</b></p>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/talk-conf42-dark.svg"><img src="assets/talk-conf42.svg" width="100%" alt="Conf42 Chaos Engineering, 2026"></picture>
<p><b>Your Monitors Approved Every Bad Fix: What Happened When AI Agents Repaired 64 Broken Pipelines</b></p>
</td>
</tr>
</table>

Earlier talks at Dreamforce, The Economist and a Snowflake workshop. Topics and bookings on [Sessionize](https://sessionize.com/akshaysharma10/).

## Writing

<p><a href="https://hackernoon.com/c/ai/writers"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-rank-dark.svg"><img src="assets/write-rank.svg" height="56" alt="Ranked number 3 Top AI Writer on HackerNoon, November 2026"></picture></a></p>

<table>
<tr>
<td width="33%" valign="top">
<a href="https://www.oreilly.com/radar/your-ai-agent-inherits-every-shortcut-in-your-data-platform/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-oreilly-dark.svg"><img src="assets/write-oreilly.svg" width="100%" alt="O'Reilly Radar"></picture></a>
<p><b><a href="https://www.oreilly.com/radar/your-ai-agent-inherits-every-shortcut-in-your-data-platform/">Your AI Agent Inherits Every Shortcut in Your Data Platform</a></b></p>
</td>
<td width="33%" valign="top">
<a href="https://engineering.salesforce.com/5-lessons-in-ai-context-engineering-why-more-context-is-not-better/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-salesforce-dark.svg"><img src="assets/write-salesforce.svg" width="100%" alt="Salesforce Engineering Blog"></picture></a>
<p><b><a href="https://engineering.salesforce.com/5-lessons-in-ai-context-engineering-why-more-context-is-not-better/">5 Lessons in AI Context Engineering: Why More Context Is Not Better</a></b></p>
</td>
<td width="33%" valign="top">
<a href="https://medium.com/snowflake/three-selects-and-a-clone-letting-an-agent-repair-a-snowflake-table-without-touching-it-4217b32773c5"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-snowflake-dark.svg"><img src="assets/write-snowflake.svg" width="100%" alt="Snowflake Builders Blog"></picture></a>
<p><b><a href="https://medium.com/snowflake/three-selects-and-a-clone-letting-an-agent-repair-a-snowflake-table-without-touching-it-4217b32773c5">Three Selects and a Clone: Letting an Agent Repair a Snowflake Table Without Touching It</a></b></p>
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://hackernoon.com/benchmarking-claude-haiku-sonnet-and-opus-on-64-broken-data-pipelines"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-hn1-dark.svg"><img src="assets/write-hn1.svg" width="100%" alt="HackerNoon"></picture></a>
<p><b><a href="https://hackernoon.com/benchmarking-claude-haiku-sonnet-and-opus-on-64-broken-data-pipelines">Benchmarking Claude Haiku, Sonnet, and Opus on 64 Broken Data Pipelines</a></b></p>
</td>
<td width="33%" valign="top">
<a href="https://hackernoon.com/how-to-evaluate-snowflake-cortex-embedding-models-for-enterprise-search"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-hn2-dark.svg"><img src="assets/write-hn2.svg" width="100%" alt="HackerNoon"></picture></a>
<p><b><a href="https://hackernoon.com/how-to-evaluate-snowflake-cortex-embedding-models-for-enterprise-search">How to Evaluate Snowflake Cortex Embedding Models for Enterprise Search</a></b></p>
</td>
<td width="33%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/write-more-dark.svg"><img src="assets/write-more.svg" width="100%" alt="More writing on DZone, HackerNoon and dev.to"></picture>
<p><b>More articles</b><br><a href="https://dzone.com/users/5620337/akshaysharma1088.html">DZone</a> · <a href="https://hackernoon.com/about/akshaysharma10">HackerNoon</a> · <a href="https://dev.to/akshaysharma10">dev.to</a></p>
</td>
</tr>
</table>

## Reviewing and community

<table>
<tr>
<td width="33%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rev-peer-dark.svg"><img src="assets/rev-peer.svg" width="100%" alt="Peer reviewer for IEEE Access and IEEE IT Professional"></picture>
<p>Reviews recorded on <a href="https://orcid.org/0009-0009-5718-2187">ORCID</a></p>
</td>
<td width="33%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rev-tpc-dark.svg"><img src="assets/rev-tpc.svg" width="100%" alt="Technical Program Committee, Springer TAIMMA 2027"></picture>
<p></p>
</td>
<td width="33%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/rev-judge-dark.svg"><img src="assets/rev-judge.svg" width="100%" alt="Hackathon judge and mentor"></picture>
<p></p>
</td>
</tr>
</table>

## Beyond engineering

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/park-banner-dark.svg"><img src="assets/park-banner.svg" width="100%" alt="64 of 64 US national parks, visited with my family"></picture></p>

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
