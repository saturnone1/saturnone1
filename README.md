<p align="center">
  <img src="assets/banner.svg" width="100%" alt="saturnone1: remote desktop, real-time messaging and AI developer tools" />
</p>

<p align="center"><a href="README.ko.md">한국어</a> · <strong>English</strong></p>

<p align="center">
  <img src="https://img.shields.io/badge/C%23_/_.NET-512BD4?style=for-the-badge&amp;logo=dotnet&amp;logoColor=white" alt="C# and .NET" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&amp;logo=cplusplus&amp;logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/Rust-B7410E?style=for-the-badge&amp;logo=rust&amp;logoColor=white" alt="Rust" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&amp;logo=typescript&amp;logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&amp;logo=go&amp;logoColor=white" alt="Go" />
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python" />
</p>
<p align="center">
  <img src="https://img.shields.io/badge/Qt-41CD52?style=flat-square&amp;logo=qt&amp;logoColor=white" alt="Qt" />
  <img src="https://img.shields.io/badge/Leptos-EF3939?style=flat-square" alt="Leptos" />
  <img src="https://img.shields.io/badge/Blazor-512BD4?style=flat-square&amp;logo=blazor&amp;logoColor=white" alt="Blazor" />
  <img src="https://img.shields.io/badge/RTI_Connext_DDS-0F6CBD?style=flat-square" alt="RTI Connext DDS" />
  <img src="https://img.shields.io/badge/MCP-7C3AED?style=flat-square" alt="Model Context Protocol" />
  <img src="https://img.shields.io/badge/RAG-0EA5E9?style=flat-square" alt="Retrieval-augmented generation" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&amp;logo=kubernetes&amp;logoColor=white" alt="Kubernetes" />
  <img src="https://img.shields.io/badge/Helm-0F1689?style=flat-square&amp;logo=helm&amp;logoColor=white" alt="Helm" />
  <img src="https://img.shields.io/badge/Visual_Studio-5C2D91?style=flat-square&amp;logo=visualstudio&amp;logoColor=white" alt="Visual Studio" />
</p>

I build tools for working on remote machines, moving messages between systems, and coding with AI.
Most of it runs on closed (offline) networks, so builds are reproducible and packaged without internet access.

## Education & career

<table>
  <tr>
    <td width="17%" valign="top"><img src="assets/logos/hanyang-university.svg" width="140" alt="Hanyang University logo" /></td>
    <td width="33%" valign="top">
      <strong>Education</strong><br />
      <a href="https://www.hanyang.ac.kr/">Hanyang University, Department of Computer Software</a><br />
      <sub>Graduated</sub>
    </td>
    <td width="17%" valign="top"><img src="assets/logos/lig-defense-aerospace.svg" width="140" alt="LIG Defense &amp; Aerospace logo" /></td>
    <td width="33%" valign="top">
      <strong>Career</strong><br />
      <a href="https://www.ligdefenseaerospace.com/">LIG Defense &amp; Aerospace</a><br />
      <img src="assets/icons/developer.svg" width="18" alt="Developer icon" /> <sub>Developer · Currently working</sub>
    </td>
  </tr>
</table>

## Featured: remote desktop for closed networks

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/saturnone1/Selene"><img src="assets/projects/selene-icon.png" width="72" align="left" alt="Selene icon" /></a>
      <h3><a href="https://github.com/saturnone1/Selene">Selene</a></h3>
      <sub>Moonlight client · C++ / Qt / Rust</sub><br /><br />
      Game and desktop streaming client with a multi-host workspace: 1 to 9 panes, PCs and web pages side by side, text clipboard exchange, Korean UI and Windows packaging for offline machines.
      <br /><br />
      <a href="https://github.com/saturnone1/Selene"><img src="assets/projects/selene-studio.png" alt="Selene Studio page: one pane in focus, the others in a strip (stand-in content)" /></a>
      <br /><sub>Studio view. Stand-in content, not a real remote screen.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/saturnone1/Helios"><img src="assets/projects/helios-icon.png" width="72" align="left" alt="Helios icon" /></a>
      <h3><a href="https://github.com/saturnone1/Helios">Helios</a></h3>
      <sub>Sunshine host · C++</sub><br /><br />
      Self-hosted stream host for Moonlight clients: sign-in screen hosting on Windows and Linux X11, clipboard exchange, a closed-network profile and stricter paired-client handling.
      <br /><br />
      <a href="https://github.com/saturnone1/Helios"><img src="assets/projects/helios-home.png" alt="Helios web UI home page" /></a>
      <br /><sub>Web UI home. Built-in notices work without internet access.</sub>
    </td>
  </tr>
</table>

> Selene and Helios are unofficial GPL-3.0 forks of [Moonlight](https://github.com/moonlight-stream/moonlight-qt) and [Sunshine](https://github.com/LizardByte/Sunshine). Most of the code is still upstream's; each README lists exactly what differs.

## Building now

| | Project | Status |
| --- | --- | --- |
| 🦀 | **[HORAI](https://github.com/saturnone1/HORAI)** | A workbench to publish, subscribe and inspect messages. **Being rewritten in Rust** (DDS, TCP and UDP crates are in; the UI will be Leptos). The working web app is the **.NET 9 + Blazor version in [`legacy/`](https://github.com/saturnone1/HORAI/tree/HEAD/legacy)**. |
| 🔎 | **[RAGFlow-LIG](https://github.com/saturnone1/RAGFlow-LIG)** | RAGFlow v1.1.0 customization for air-gapped networks: Docker Compose and Helm deployment, offline image transfer, Korean UI, OCR on the uploader's own PC, and a management MCP adapter. |
| 🧰 | **[AI-Dev-Environment](https://github.com/saturnone1/AI-Dev-Environment)** | New to public: a personal bootstrap for an AI-assisted development setup (agent CLIs, MCP servers). |

## GitHub in four cards

The 2×2 layout follows [github-profile-summary-cards](https://github.com/vn7n24fzkq/github-profile-summary-cards) (profile details, repos per language, most commit language, stats). Every card is a static, theme-independent SVG built by [`tools/build_assets.py`](tools/build_assets.py) from public `gh api` data (snapshot 2026-12-28): no runtime external image service, and no `<picture>` theme split needed.

<table>
  <tr>
    <td width="50%"><img src="assets/card-profile.svg" width="340" alt="Profile details: 2,289 contributions in 12 months, 51 public repositories, 2 followers, 6 following" /></td>
    <td width="50%"><img src="assets/card-repos-language.svg" width="340" alt="Repos per language: C# 14, Rust 4, C++ 3, Python 3, HTML 3, TypeScript 2, Other 12 across 41 public non-fork repositories" /></td>
  </tr>
  <tr>
    <td width="50%"><img src="assets/card-commit-language.svg" width="340" alt="Most commit language: C# 331, TypeScript 300, Rust 161, Go 49, C++ 28, PowerShell 18, Other 8 commits" /></td>
    <td width="50%"><img src="assets/card-stats.svg" width="340" alt="Stats: 2 stars, 1 fork, 51 public repositories, 1,929 commits, 289 pull requests, 13 issues" /></td>
  </tr>
</table>

## At a glance

<p align="center">
  <img src="assets/radar.svg" width="640" alt="Radar chart: commits per focus area in the last 12 months. AI tools and RAG 461, Windows and .NET apps 200, Real-time messaging 108, Remote desktop and media 113, Infra and delivery 13." />
</p>

<p align="center">
  <img src="assets/languages.svg" width="640" alt="Primary language of featured repositories: C# 10, C++ 3, PowerShell 2, Rust 2, TypeScript 1, Go 1, Python 1, none detected 1." />
</p>

<sub>Both charts are generated by [`tools/build_assets.py`](tools/build_assets.py) from public GitHub data (snapshot 2026-12-28): 21 featured non-fork repositories, 895 commits authored by this account since 2025-12-28. Radar radius = 100 × ln(1 + commits) / ln(1 + commits of the busiest axis), so small areas stay visible; the raw counts are printed on the chart. Forks and history-free snapshot repositories are not counted.</sub>

## Work by area

| Area | Projects |
| --- | --- |
| **Remote desktop and media** | [Selene](https://github.com/saturnone1/Selene) · [Helios](https://github.com/saturnone1/Helios) · [DesktopSplitter](https://github.com/saturnone1/DesktopSplitter) (nine-slot display layouts, multi-monitor stability) · [VNC_Window](https://github.com/saturnone1/VNC_Window) (browser remote-view prototype) |
| **Real-time messaging** | [HORAI](https://github.com/saturnone1/HORAI) · [DDSClient](https://github.com/saturnone1/DDSClient) with [DDS_Nuget](https://github.com/saturnone1/DDS_Nuget) (.NET) and [DDS_CPP](https://github.com/saturnone1/DDS_CPP) (C++20) · [DDS Discovery Service](https://github.com/saturnone1/DDS_Discovery_Service) (RTPS/SPDP relay for Kubernetes) · [MAKRTI Client](https://github.com/saturnone1/MAKRTI_Client) (HLA client core) |
| **AI tools and RAG** | [Cline for Visual Studio 2022](https://github.com/saturnone1/Cline_for_VisualStudio_2022_17.12) · [LIGClaw](https://github.com/saturnone1/LIGClaw) (local-first Windows assistant) · [MCP Server Bundle](https://github.com/saturnone1/MCP-Servers-LIG) · [VS MCP Server](https://github.com/saturnone1/vs_2022_mcp) · [RAGFlow-LIG](https://github.com/saturnone1/RAGFlow-LIG) · [Link16 RAG](https://github.com/saturnone1/Link16_RAG) |
| **Windows and .NET apps** | [StockTrader](https://github.com/saturnone1/stock-trader) (strategy backtesting, Blazor) · [DnA Office](https://github.com/saturnone1/dna-office) (Office AI add-in, AGPL-3.0 fork) · [antiblocker](https://github.com/saturnone1/antiblocker) (download proxy with SSRF guards) |
| **Infrastructure and delivery** | [Neuxs-Gitea](https://github.com/saturnone1/Neuxs-Gitea) (Nexus bundle for air-gapped networks) · [Engineering Standards](https://github.com/saturnone1/Engineering-Standards) (reusable PR checks) |

## 2026 timeline

Repository creation dates on GitHub; December shows the latest merged work.

<p align="center">
  <img src="assets/timeline-en.svg" width="640" alt="2026 timeline of repository creation" />
</p>

## Forks and contributions

Upstream projects I keep a fork of, for contributing or local customization. They are not my own work.

[artifact-keeper](https://github.com/saturnone1/artifact-keeper) and [artifact-keeper-web](https://github.com/saturnone1/artifact-keeper-web) (artifact registry) · [AutoRAG](https://github.com/saturnone1/AutoRAG) (local RAG) · [moonlight-common-c](https://github.com/saturnone1/moonlight-common-c) (GameStream protocol core) · [qmdnsengine](https://github.com/saturnone1/qmdnsengine) (mDNS for Qt)

<details>
<summary>Archive: older and study projects</summary>

[TurtleBot3 RL navigation](https://github.com/saturnone1/TurtleBot3-Navigation-by-QLearning-SARSA-DQN) · [System Control Dashboard](https://github.com/saturnone1/System-Control-Dashboard---WinUI) · [SQL_Researcher](https://github.com/saturnone1/SQL_Researcher.github.io) · [saturnone1.github.io](https://github.com/saturnone1/saturnone1.github.io) · [Cline for VS 2022 (17.0, historical)](https://github.com/saturnone1/Cline_for_VisualStudio_2022_17.0)

</details>

## How I build

- Keep runtime boundaries explicit and components independently testable.
- Prefer reproducible, offline-friendly builds over machine-specific setup.
- Treat validation, packaging and operational documentation as product features.
- Say what is unverified: the Helios README states it makes no speed claim because none has been measured.
