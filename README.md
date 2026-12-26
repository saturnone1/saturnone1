<p align="center">
  <img src="assets/profile-banner.png" width="100%" alt="Abstract distributed systems and AI developer tooling network" />
</p>

<h1 align="center">saturnone1</h1>

<p align="center"><a href="README.ko.md">한국어</a> · <strong>English</strong></p>

<p align="center">
  <strong>Windows &amp; .NET engineer building AI developer tools and distributed systems</strong><br />
  Visual Studio extensions · MCP integrations · DDS · NATS · gRPC · RAG
</p>

<p align="center">
  <img src="https://img.shields.io/badge/.NET-512BD4?style=for-the-badge&amp;logo=dotnet&amp;logoColor=white" alt=".NET" />
  <img src="https://img.shields.io/badge/C%23-512BD4?style=for-the-badge&amp;logo=csharp&amp;logoColor=white" alt="C#" />
  <img src="https://img.shields.io/badge/Visual_Studio-5C2D91?style=for-the-badge&amp;logo=visualstudio&amp;logoColor=white" alt="Visual Studio" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&amp;logo=typescript&amp;logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&amp;logo=nodedotjs&amp;logoColor=white" alt="Node.js" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&amp;logo=cplusplus&amp;logoColor=white" alt="C++" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&amp;logo=docker&amp;logoColor=white" alt="Docker" />
  <img src="https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&amp;logo=kubernetes&amp;logoColor=white" alt="Kubernetes" />
  <img src="https://img.shields.io/badge/MCP-7C3AED?style=flat-square" alt="Model Context Protocol" />
  <img src="https://img.shields.io/badge/DDS-00A6A6?style=flat-square" alt="Data Distribution Service" />
  <img src="https://img.shields.io/badge/gRPC-244C5A?style=flat-square&amp;logo=grpc&amp;logoColor=white" alt="gRPC" />
</p>

## Focus

| AI developer tooling | Distributed systems | Engineering delivery |
| --- | --- | --- |
| Visual Studio extensions, local-first assistants, MCP servers, and RAG services | DDS/RTPS, NATS, gRPC, real-time messaging, and Kubernetes networking | Reproducible builds, offline deployment, validation automation, and explicit architecture |

## Featured projects

| Project | What it demonstrates |
| --- | --- |
| **[Signal Forge](https://github.com/saturnone1/Signal-Forge)** | Web-based DDS workbench using DDSClient, with message modules, topic/QoS configuration, and publish/subscribe workflows. |
| **[Cline for Visual Studio 2022](https://github.com/saturnone1/Cline_for_VisualStudio_2022_17.12)** | Cline-style AI coding agent with a VSIX host, WebView2 UI, Node.js sidecar, and shared packaging for Visual Studio 17.0 and 17.12. |
| **[VS MCP Server for Visual Studio 2022](https://github.com/saturnone1/vs_2022_mcp)** | MCP server port adapted for Visual Studio 2022 17.12 and .NET 9. |
| **[MCP Server Bundle](https://github.com/saturnone1/MCP-Servers-LIG)** | C#/.NET MCP servers spanning developer tools, databases, infrastructure, and Windows engineering applications. |
| **[DDS Discovery Service](https://github.com/saturnone1/DDS_Discovery_Service)** | Active-active RTPS/SPDP relay for RTI Connext DDS participants in Kubernetes networks without reliable multicast discovery. |
| **[LIGClaw](https://github.com/saturnone1/LIGClaw)** | v0.6.0 Windows assistant development baseline: conversation, approved Windows tools, local memory/jobs, and MCP over a Desktop-owned JSON-RPC boundary. Beta release gates and dependency provenance are documented in the repository. |

## More work

| Area | Projects |
| --- | --- |
| Offline remote desktop | [Selene](https://github.com/saturnone1/Selene) — Moonlight client customized for offline remote desktop and multi-host workspaces · [Helios](https://github.com/saturnone1/Helios) — Sunshine server customized for offline remote desktop and configurable Linux display resolution · [DesktopSplitter](https://github.com/saturnone1/DesktopSplitter) — split one physical monitor into real virtual monitors (IddCx) |
| DDS | [DDSClient](https://github.com/saturnone1/DDSClient) — C# and C++ DDS libraries, CLI, message-module generation and offline build packaging · [DDS_Nuget](https://github.com/saturnone1/DDS_Nuget) and [DDS_CPP](https://github.com/saturnone1/DDS_CPP) — the C# and C++ submodules |
| RAG and knowledge | [RAGFlow-LIG](https://github.com/saturnone1/RAGFlow-LIG) — RAGFlow v1.1.0 customization for air-gapped deployment · [Link16 RAG](https://github.com/saturnone1/Link16_RAG) — .NET 9 REST RAG service with SQLite-backed retrieval |
| Office and trading | [DnA Office](https://github.com/saturnone1/dna-office) — Excel/Word/PowerPoint AI add-in (AGPL-3.0) · [StockTrader](https://github.com/saturnone1/stock-trader) — .NET 10 strategy backtesting and trading app with a Svelte UI |
| Air-gapped platform and HLA | [Neuxs-Gitea](https://github.com/saturnone1/Neuxs-Gitea) — Gitea + Harbor air-gapped platform · [MAKRTI Client](https://github.com/saturnone1/MAKRTI_Client) — C++17/C# HLA client skeleton (Apache-2.0) |
| Utilities and standards | [antiblocker](https://github.com/saturnone1/antiblocker) — password-gated download proxy · [VNC_Window](https://github.com/saturnone1/VNC_Window) — browser remote-view prototype · [Engineering Standards](https://github.com/saturnone1/Engineering-Standards) — reusable PR policy workflow |
| Archive | [TurtleBot3 RL navigation](https://github.com/saturnone1/TurtleBot3-Navigation-by-QLearning-SARSA-DQN) · [System Control Dashboard](https://github.com/saturnone1/System-Control-Dashboard---WinUI) · [SQL_Researcher](https://github.com/saturnone1/SQL_Researcher.github.io) · [saturnone1.github.io](https://github.com/saturnone1/saturnone1.github.io) |

## How I build

- Keep runtime boundaries explicit and components independently testable.
- Prefer reproducible, offline-friendly builds over machine-specific setup.
- Treat validation, packaging, and operational documentation as product features.
- Preserve project history while making active ownership and compatibility clear.

<p align="center">
  <sub>Building practical tools at the intersection of IDEs, AI agents, and real-time distributed systems.</sub>
</p>
