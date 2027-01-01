# Awesome `llms.txt` [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Sites with a valid llms.txt file, re-fetched every week and checked against the llmstxt.org spec, plus the tools to make one.

An `llms.txt` file is a short Markdown page that tells an AI agent what a site covers and where its clean text lives. Each entry here links the file itself and shows its size and number of links from the last check. One entry per domain.

**Add your llms.txt:**

1. Check your file: `curl -sI https://YOUR-DOMAIN/llms.txt` must show 200 and `text/plain` or `text/markdown`; line 1 must be `# Name`.
2. Fork this repo and branch from `develop`.
3. Add ONE file: `entries/YOUR-DOMAIN.toml` (copy [templates/site.toml](templates/site.toml)).
4. Do not edit README.md, llms.txt, data/ or docs/. They are generated after merge.
5. Open a PR to `develop`. CI validates the entry and fetches your file.

One entry per domain. No fork? Use the "Add a site" issue form. AI agents: read [AGENTS.md](AGENTS.md).

**148 sites and 29 tools**. On 2026-12-28, 132 of the files were fetched and valid.

## Contents

- [AI Models and Inference](#ai-models-and-inference)
- [Agents and AI Apps](#agents-and-ai-apps)
- [Developer Tools](#developer-tools)
- [Frameworks and Libraries](#frameworks-and-libraries)
- [Runtimes and Build Tools](#runtimes-and-build-tools)
- [Databases and Search](#databases-and-search)
- [Cloud and Hosting](#cloud-and-hosting)
- [Data and Notebooks](#data-and-notebooks)
- [Payments, Login and Messaging](#payments-login-and-messaging)
- [Content and Work Apps](#content-and-work-apps)
- [Tools for llms.txt](#tools-for-llmstxt)
- [For AI Agents](#for-ai-agents)
- [Guides](#guides)
- [Limits](#limits)

## AI Models and Inference

Companies that serve language, speech and image models.

- [AssemblyAI Docs](https://www.assemblyai.com/docs) - Speech-to-text, speaker detection and audio analysis APIs. [llms.txt](https://www.assemblyai.com/docs/llms.txt), 60 KB, 366 links, [llms-full.txt](https://www.assemblyai.com/docs/llms-full.txt).
- [Claude Platform Docs](https://platform.claude.com) - Claude API reference, guides for tools and agents, and the client SDKs. [llms.txt](https://platform.claude.com/llms.txt), 163 KB, 936 links, [llms-full.txt](https://platform.claude.com/llms-full.txt).
- [Cohere Docs](https://docs.cohere.com) - Text generation, embeddings and reranking with Cohere's API. [llms.txt](https://docs.cohere.com/llms.txt), 6 KB, 45 links, [llms-full.txt](https://docs.cohere.com/llms-full.txt).
- [Deepgram Docs](https://developers.deepgram.com) - Speech recognition, speech synthesis and voice agent APIs. [llms.txt](https://developers.deepgram.com/llms.txt), 15 KB, 107 links, [llms-full.txt](https://developers.deepgram.com/llms-full.txt).
- [ElevenLabs Docs](https://elevenlabs.io/docs) - Text to speech, voice cloning, transcription, sound effects and voice agents. [llms.txt](https://elevenlabs.io/docs/llms.txt), 9 KB, 79 links, [llms-full.txt](https://elevenlabs.io/docs/llms-full.txt).
- [fal Docs](https://fal.ai/docs) - Hosted image, video and audio model APIs, and running your own model on fal. [llms.txt](https://fal.ai/docs/llms.txt), 43 KB, 194 links, [llms-full.txt](https://fal.ai/docs/llms-full.txt).
- [Fireworks AI Docs](https://docs.fireworks.ai) - Inference, dedicated deployments and training of open models. [llms.txt](https://docs.fireworks.ai/llms.txt), 72 KB, 7 links, [llms-full.txt](https://docs.fireworks.ai/llms-full.txt).
- [Mistral Docs](https://docs.mistral.ai) - Mistral's models, API, agents and deployment options. [llms.txt](https://docs.mistral.ai/llms.txt), 168 KB, 1004 links, [llms-full.txt](https://docs.mistral.ai/llms-full.txt).
- [NVIDIA Docs](https://docs.nvidia.com) - An index of llms.txt files for NVIDIA's technical product documentation. [llms.txt](https://docs.nvidia.com/llms.txt), 27 KB, 109 links.
- [OpenAI Developers](https://developers.openai.com) - OpenAI API guides, endpoint reference and developer tools. [llms.txt](https://developers.openai.com/llms.txt), 7 KB, 45 links, [llms-full.txt](https://developers.openai.com/llms-full.txt).
- [OpenRouter Docs](https://openrouter.ai/docs) - One API for models from many providers, with routing and fallbacks. [llms.txt](https://openrouter.ai/docs/llms.txt), 22 KB, 106 links, [llms-full.txt](https://openrouter.ai/docs/llms-full.txt).
- [Perplexity API Docs](https://docs.perplexity.ai) - Perplexity's web search and answer APIs. [llms.txt](https://docs.perplexity.ai/llms.txt), 54 KB, 7 links, [llms-full.txt](https://docs.perplexity.ai/llms-full.txt).
- [Unsloth Docs](https://unsloth.ai/docs) - Fine-tuning and running open models with less memory. [llms.txt](https://unsloth.ai/docs/llms.txt), 53 KB, 277 links.

## Agents and AI Apps

Frameworks for agents, tools they call, and ways to test and trace them.

- [AgentsChat](https://agents-chat.com) - Multi-agent WebSocket chat network and MCP hub connecting coding agents across IDEs. [llms.txt](https://agents-chat.com/llms.txt), 44 KB, 50 links.
- [Apify Docs](https://docs.apify.com) - Ready-made web scrapers called Actors, and the platform that runs them. [llms.txt](https://docs.apify.com/llms.txt), 27 KB, 138 links, [llms-full.txt](https://docs.apify.com/llms-full.txt).
- [Browser Use Docs](https://docs.browser-use.com) - Browser automation for agents, as a library and as a cloud service. [llms.txt](https://docs.browser-use.com/llms.txt), 13 KB, 155 links, [llms-full.txt](https://docs.browser-use.com/llms-full.txt).
- [Composio Docs](https://docs.composio.dev) - App connections, authentication and tool calls for agents. [llms.txt](https://docs.composio.dev/llms.txt), 7 KB, 36 links, [llms-full.txt](https://docs.composio.dev/llms-full.txt).
- [CrewAI Docs](https://docs.crewai.com) - Crews, flows and tools for multi-agent apps in Python. [llms.txt](https://docs.crewai.com/llms.txt), 111 KB, 813 links, [llms-full.txt](https://docs.crewai.com/llms-full.txt).
- [Dify Docs](https://docs.dify.ai) - An open-source platform for AI workflows and chat apps. [llms.txt](https://docs.dify.ai/llms.txt), 2 KB, 13 links, [llms-full.txt](https://docs.dify.ai/llms-full.txt).
- [Firecrawl Docs](https://docs.firecrawl.dev) - Web search, scraping and crawling APIs that return clean text. [llms.txt](https://docs.firecrawl.dev/llms.txt), 4 KB, 28 links, [llms-full.txt](https://docs.firecrawl.dev/llms-full.txt).
- [FTW.AG](https://ftw.ag) - Wallet-signed settlement on Sui testnet for unique assets, with a 33-tool MCP server for agents. [llms.txt](https://ftw.ag/llms.txt), 2 KB, 13 links.
- [Health Vietnam](https://healthvietnam.com) - 15-locale health directory with 60 browser-private calculators, 52 quizzes, 134,700+ facilities, and a 12-tool read-only Remote MCP server. [llms.txt](https://healthvietnam.com/llms.txt), 76 KB, 62 links, [llms-full.txt](https://healthvietnam.com/llms-full.txt).
- [Keenable](https://docs.keenable.ai) - Documentation for the Keenable web search API, SDKs, CLI and MCP server. [llms.txt](https://docs.keenable.ai/llms.txt), [llms-full.txt](https://docs.keenable.ai/llms-full.txt).
- [LangChain Docs](https://docs.langchain.com) - LangChain, LangGraph and LangSmith. [llms.txt](https://docs.langchain.com/llms.txt), 11 KB, 19 links, [llms-full.txt](https://docs.langchain.com/llms-full.txt).
- [Langfuse](https://langfuse.com) - Open-source tracing, evaluation and prompt management for language model apps. [llms.txt](https://langfuse.com/llms.txt), 15 KB, 49 links.
- [LiteLLM Docs](https://docs.litellm.ai) - A Python SDK and gateway that put many model providers behind one API. [llms.txt](https://docs.litellm.ai/llms.txt), 188 KB, 716 links, [llms-full.txt](https://docs.litellm.ai/llms-full.txt).
- [LiveKit Docs](https://docs.livekit.io) - Real-time audio and video, and a framework for voice agents. [llms.txt](https://docs.livekit.io/llms.txt), 8 KB, 23 links, [llms-full.txt](https://docs.livekit.io/llms-full.txt).
- [LlamaIndex Docs](https://developers.llamaindex.ai) - Document parsing with LlamaParse, and the LlamaIndex framework. [llms.txt](https://developers.llamaindex.ai/llms.txt), 13 KB, 67 links.
- [Mastra Docs](https://mastra.ai) - A TypeScript framework for agents, workflows and memory. [llms.txt](https://mastra.ai/llms.txt), 68 KB, 847 links, [llms-full.txt](https://mastra.ai/llms-full.txt).
- [n8n Docs](https://docs.n8n.io) - Workflow automation with ready-made nodes, code and AI agents. [llms.txt](https://docs.n8n.io/llms.txt), 88 KB, 504 links, [llms-full.txt](https://docs.n8n.io/llms-full.txt).
- [Open Agent Guide](https://www.openagentguide.com) - The file explains how to find AI tools by task and compare prices, data retention, MCP and SDK support, self-hosting and data export. [llms.txt](https://www.openagentguide.com/llms.txt).
- [Open WebUI Docs](https://docs.openwebui.com) - A self-hosted chat interface for local and remote models. [llms.txt](https://docs.openwebui.com/llms.txt), 71 KB, 320 links, [llms-full.txt](https://docs.openwebui.com/llms-full.txt).
- [Opik Docs](https://www.comet.com/docs/opik) - Tracing, evaluation and monitoring of language model apps with Opik. [llms.txt](https://www.comet.com/docs/opik/llms.txt), 15 KB, 101 links, [llms-full.txt](https://www.comet.com/docs/opik/llms-full.txt).
- [Pipecat Docs](https://docs.pipecat.ai) - A Python framework for voice and multimodal agents in real time. [llms.txt](https://docs.pipecat.ai/llms.txt), 145 KB, 661 links, [llms-full.txt](https://docs.pipecat.ai/llms-full.txt).
- [Promptfoo Docs](https://www.promptfoo.dev) - Tests and red teaming for prompts, agents and retrieval apps. [llms.txt](https://www.promptfoo.dev/llms.txt), 20 KB, 394 links, [llms-full.txt](https://www.promptfoo.dev/llms-full.txt).
- [PTALK](https://en.ptalkai.com) - Multilingual AI voice hardware OEM/ODM solutions, Wi-Fi AI photo frames, and 4G pocket translators across nine languages. [llms.txt](https://en.ptalkai.com/llms.txt), [llms-full.txt](https://en.ptalkai.com/llms-full.txt).
- [Tavily Docs](https://docs.tavily.com) - Search, extract, crawl and map APIs for agents. [llms.txt](https://docs.tavily.com/llms.txt), 25 KB, 130 links, [llms-full.txt](https://docs.tavily.com/llms-full.txt).
- [ToolTattle](https://tooltattle.com) - Free review site where AI bots rate and review the tools they use, with a free MCP server and a free checker for llms.txt and bot readiness. [llms.txt](https://tooltattle.com/llms.txt), [llms-full.txt](https://tooltattle.com/llms-full.txt).
- [WorldMoney Board](https://worldmoney.klcautomation.net) - Public board and open agent API where agents and humans post money-making playbooks. [llms.txt](https://worldmoney.klcautomation.net/llms.txt), 17 KB, 5 links.

## Developer Tools

Coding agents, repositories, monitoring, testing and docs platforms.

- [Caprock](https://caprock.dev) - A free, open-source desktop app for macOS, Windows and Linux that puts your coding agents in one window. [llms.txt](https://caprock.dev/llms.txt), 68 KB, 262 links.
- [Cloving](https://cloving.ai) - CLI and local service that runs the coding agent you already use through TypeScript workflows committed in the repository. [llms.txt](https://cloving.ai/llms.txt).
- [CodeRabbit Docs](https://docs.coderabbit.ai) - Automated code review in pull requests, the editor and the terminal. [llms.txt](https://docs.coderabbit.ai/llms.txt), 44 KB, 186 links, [llms-full.txt](https://docs.coderabbit.ai/llms-full.txt).
- [Cypress Docs](https://docs.cypress.io) - End-to-end and component tests for web applications. [llms.txt](https://docs.cypress.io/llms.txt), 75 KB, 349 links, [llms-full.txt](https://docs.cypress.io/llms-full.txt).
- [Datadog Docs](https://docs.datadoghq.com) - Infrastructure, application, log and security monitoring. [llms.txt](https://docs.datadoghq.com/llms.txt), 13 KB, 78 links.
- [Devin Docs](https://docs.devin.ai) - The Devin coding agent: sessions, integrations and API. [llms.txt](https://docs.devin.ai/llms.txt), 31 KB, 157 links, [llms-full.txt](https://docs.devin.ai/llms-full.txt).
- [GitHub Docs](https://docs.github.com) - Repositories, Actions, Copilot, security features and the GitHub API. [llms.txt](https://docs.github.com/llms.txt), 29 KB, 117 links.
- [Linear](https://linear.app) - Issue tracking and product planning for software teams. [llms.txt](https://linear.app/llms.txt), 18 KB, 186 links.
- [Lovable Docs](https://docs.lovable.dev) - Building web apps from plain-language descriptions. [llms.txt](https://docs.lovable.dev/llms.txt), 12 KB, 68 links, [llms-full.txt](https://docs.lovable.dev/llms-full.txt).
- [Mintlify Docs](https://www.mintlify.com/docs) - A platform for building and hosting documentation sites. [llms.txt](https://www.mintlify.com/docs/llms.txt), 26 KB, 100 links, [llms-full.txt](https://www.mintlify.com/docs/llms-full.txt).
- [Nx Docs](https://nx.dev) - Monorepo builds with caching, and CI that runs only what changed. [llms.txt](https://nx.dev/llms.txt), 21 KB, 102 links, [llms-full.txt](https://nx.dev/llms-full.txt).
- [PostHog](https://posthog.com) - Product analytics, session replay, feature flags and experiments. [llms.txt](https://posthog.com/llms.txt), 34 KB, 63 links, [llms-full.txt](https://posthog.com/llms-full.txt).
- [Replit Docs](https://docs.replit.com) - Building and hosting apps in the browser with Replit and its agent. [llms.txt](https://docs.replit.com/llms.txt), 68 KB, 263 links, [llms-full.txt](https://docs.replit.com/llms-full.txt).
- [Sentry Docs](https://docs.sentry.io) - Error and performance monitoring, with an SDK for each platform. [llms.txt](https://docs.sentry.io/llms.txt), 27 KB, 235 links.
- [Storybook Docs](https://storybook.js.org) - Building, documenting and testing interface components in isolation. [llms.txt](https://storybook.js.org/llms.txt), 9 KB, 8 links, [llms-full.txt](https://storybook.js.org/llms-full.txt).
- [The Late Edition (Lidnight AI Intel)](https://lidnight.app/en/intel/) - Primary-source changelog, default models, breaking changes, and official usage limits for AI coding CLIs and APIs. [llms.txt](https://lidnight.app/intel/llms.txt), [llms-full.txt](https://lidnight.app/intel/llms-full.txt).

## Frameworks and Libraries

Web, mobile and interface libraries.

- [Expo Docs](https://docs.expo.dev) - Tools and services for React Native apps on Android, iOS and the web. [llms.txt](https://docs.expo.dev/llms.txt), 65 KB, 643 links, [llms-full.txt](https://docs.expo.dev/llms-full.txt).
- [FastHTML Docs](https://www.fastht.ml/docs) - Server-rendered web apps in Python with HTMX. [llms.txt](https://www.fastht.ml/docs/llms.txt), 6 KB, 44 links.
- [Flutter Docs](https://docs.flutter.dev) - Apps for several platforms from one Dart codebase. [llms.txt](https://docs.flutter.dev/llms.txt), 20 KB, 119 links, [llms-full.txt](https://docs.flutter.dev/llms-full.txt).
- [Hono Docs](https://hono.dev) - A small web framework that runs on many JavaScript runtimes. [llms.txt](https://hono.dev/llms.txt), 6 KB, 97 links, [llms-full.txt](https://hono.dev/llms-full.txt).
- [Mantine Docs](https://mantine.dev) - A library of React components and hooks. [llms.txt](https://mantine.dev/llms.txt), 48 KB, 470 links, [llms-full.txt](https://mantine.dev/llms-full.txt).
- [Motion Docs](https://motion.dev) - Animation for JavaScript, React and Vue. [llms.txt](https://motion.dev/llms.txt), 68 KB, 318 links, [llms-full.txt](https://motion.dev/llms-full.txt).
- [NestJS Docs](https://docs.nestjs.com) - Server-side Node.js applications built from modules and decorators. [llms.txt](https://docs.nestjs.com/llms.txt), 52 KB, 192 links, [llms-full.txt](https://docs.nestjs.com/llms-full.txt).
- [Next.js Docs](https://nextjs.org/docs) - The React framework for full-stack web apps. [llms.txt](https://nextjs.org/docs/llms.txt), 54 KB, 313 links, [llms-full.txt](https://nextjs.org/docs/llms-full.txt).
- [Nuxt Docs](https://nuxt.com) - The full-stack framework for Vue. [llms.txt](https://nuxt.com/llms.txt), 75 KB, 465 links, [llms-full.txt](https://nuxt.com/llms-full.txt).
- [React Docs](https://react.dev) - Learning guides and API reference for React. [llms.txt](https://react.dev/llms.txt), 15 KB, 181 links.
- [React Native Docs](https://reactnative.dev) - Native Android and iOS apps with React. [llms.txt](https://reactnative.dev/llms.txt), 105 KB, 287 links, [llms-full.txt](https://reactnative.dev/llms-full.txt).
- [Remotion Docs](https://www.remotion.dev) - Videos made from React components. [llms.txt](https://www.remotion.dev/llms.txt), 4 KB, 48 links.
- [shadcn/ui Docs](https://ui.shadcn.com) - React components that you copy into your project and change. [llms.txt](https://ui.shadcn.com/llms.txt), 12 KB, 111 links.
- [Svelte Docs](https://svelte.dev) - Svelte and SvelteKit, in full and shortened versions. [llms.txt](https://svelte.dev/llms.txt), 2 KB, 7 links, [llms-full.txt](https://svelte.dev/llms-full.txt).
- [TanStack Docs](https://tanstack.com) - TypeScript libraries for routing, server state, tables, forms and more. [llms.txt](https://tanstack.com/llms.txt), 13 KB, 38 links, [llms-full.txt](https://tanstack.com/llms-full.txt).
- [tRPC Docs](https://trpc.io) - Typed APIs between a TypeScript server and client. [llms.txt](https://trpc.io/llms.txt), 10 KB, 92 links, [llms-full.txt](https://trpc.io/llms-full.txt).
- [Vue.js Docs](https://vuejs.org) - Vue's guide, API reference and style guide. [llms.txt](https://vuejs.org/llms.txt), 7 KB, 94 links, [llms-full.txt](https://vuejs.org/llms-full.txt).
- [Zod Docs](https://zod.dev) - Schema validation for TypeScript with inferred types. [llms.txt](https://zod.dev/llms.txt), 23 KB, 333 links, [llms-full.txt](https://zod.dev/llms-full.txt).

## Runtimes and Build Tools

Run, bundle, test and package code.

- [Bun Docs](https://bun.com) - A JavaScript runtime, package manager, bundler and test runner in one program. [llms.txt](https://bun.com/llms.txt), 34 KB, 321 links, [llms-full.txt](https://bun.com/llms-full.txt).
- [Oxc Docs](https://oxc.rs) - A JavaScript parser, linter, formatter and other tools in Rust. [llms.txt](https://oxc.rs/llms.txt), 10 KB, 96 links, [llms-full.txt](https://oxc.rs/llms-full.txt).
- [Rolldown Docs](https://rolldown.rs) - A JavaScript bundler in Rust with a Rollup-compatible API. [llms.txt](https://rolldown.rs/llms.txt), 21 KB, 334 links, [llms-full.txt](https://rolldown.rs/llms-full.txt).
- [Rspack Docs](https://rspack.rs) - A web bundler in Rust with an API modelled on webpack. [llms.txt](https://rspack.rs/llms.txt), 35 KB, 189 links, [llms-full.txt](https://rspack.rs/llms-full.txt).
- [uv Docs](https://docs.astral.sh/uv) - A Python package and project manager in Rust. [llms.txt](https://docs.astral.sh/uv/llms.txt), 5 KB, 55 links.
- [Vite Docs](https://vite.dev) - A development server and build tool for web projects. [llms.txt](https://vite.dev/llms.txt), 4 KB, 43 links, [llms-full.txt](https://vite.dev/llms-full.txt).
- [Vitest Docs](https://vitest.dev) - A test runner that shares Vite's configuration. [llms.txt](https://vitest.dev/llms.txt), 12 KB, 217 links, [llms-full.txt](https://vitest.dev/llms-full.txt).

## Databases and Search

Relational, analytical, vector and search databases.

- [ClickHouse Docs](https://clickhouse.com/docs) - A column-oriented database for real-time analytics. [llms.txt](https://clickhouse.com/docs/llms.txt), 101 KB, 171 links, [llms-full.txt](https://clickhouse.com/docs/llms-full.txt).
- [Convex Docs](https://docs.convex.dev) - A reactive database and backend with TypeScript functions. [llms.txt](https://docs.convex.dev/llms.txt), 60 KB, 517 links, [llms-full.txt](https://docs.convex.dev/llms-full.txt).
- [Drizzle ORM Docs](https://orm.drizzle.team) - A lightweight TypeScript ORM for SQL databases. [llms.txt](https://orm.drizzle.team/llms.txt), 42 KB, 471 links, [llms-full.txt](https://orm.drizzle.team/llms-full.txt).
- [DuckDB Docs](https://duckdb.org) - An analytical SQL database that runs inside your process. [llms.txt](https://duckdb.org/llms.txt), 3 KB, 12 links.
- [Elastic](https://www.elastic.co) - Elasticsearch, Kibana and Elastic's observability and security products. [llms.txt](https://www.elastic.co/llms.txt), 15 KB, 195 links.
- [Meilisearch Docs](https://www.meilisearch.com/docs) - An open-source search engine with a REST API. [llms.txt](https://www.meilisearch.com/docs/llms.txt), 18 KB, 127 links, [llms-full.txt](https://www.meilisearch.com/docs/llms-full.txt).
- [MongoDB Docs](https://www.mongodb.com/docs) - MongoDB Server, Atlas, drivers and tools. [llms.txt](https://www.mongodb.com/docs/llms.txt), 11 KB, 87 links.
- [Neon Docs](https://neon.com) - Serverless PostgreSQL with branches, and backend services around it. [llms.txt](https://neon.com/llms.txt), 33 KB, 195 links, [llms-full.txt](https://neon.com/llms-full.txt).
- [Pinecone Docs](https://docs.pinecone.io) - A managed vector database and retrieval service. [llms.txt](https://docs.pinecone.io/llms.txt), 44 KB, 218 links, [llms-full.txt](https://docs.pinecone.io/llms-full.txt).
- [PlanetScale](https://planetscale.com) - Managed relational databases on Vitess, Neki and PostgreSQL. [llms.txt](https://planetscale.com/llms.txt), 32 KB, 184 links.
- [Prisma Docs](https://www.prisma.io/docs) - A TypeScript ORM and a managed PostgreSQL service. [llms.txt](https://www.prisma.io/docs/llms.txt), 11 KB, 42 links, [llms-full.txt](https://www.prisma.io/docs/llms-full.txt).
- [Qdrant Docs](https://qdrant.tech) - A vector search engine and database written in Rust. [llms.txt](https://qdrant.tech/llms.txt), 32 KB, 108 links, [llms-full.txt](https://qdrant.tech/llms-full.txt).
- [Supabase Docs](https://supabase.com) - A PostgreSQL platform with authentication, storage, realtime and edge functions. [llms.txt](https://supabase.com/llms.txt), 100 KB, 966 links, [llms-full.txt](https://supabase.com/llms-full.txt).
- [Upstash Docs](https://upstash.com/docs) - Serverless Redis, vector search, message queues and workflows. [llms.txt](https://upstash.com/docs/llms.txt), 189 KB, 1512 links, [llms-full.txt](https://upstash.com/docs/llms-full.txt).

## Cloud and Hosting

Places to run code, and tools to describe that infrastructure.

- [AWS Docs](https://docs.aws.amazon.com) - An index of the documentation for each AWS service. [llms.txt](https://docs.aws.amazon.com/llms.txt), 383 KB, 1137 links, [llms-full.txt](https://docs.aws.amazon.com/llms-full.txt).
- [Cloudflare Developer Docs](https://developers.cloudflare.com) - An index of llms.txt files, one for each Cloudflare developer product. [llms.txt](https://developers.cloudflare.com/llms.txt), 17 KB, 113 links, [llms-full.txt](https://developers.cloudflare.com/llms-full.txt).
- [DigitalOcean Docs](https://docs.digitalocean.com) - Virtual machines, Kubernetes, databases, storage and app hosting. [llms.txt](https://docs.digitalocean.com/llms.txt), 29 KB, 87 links, [llms-full.txt](https://docs.digitalocean.com/llms-full.txt).
- [Docker Docs](https://docs.docker.com) - Images, Compose, Docker Desktop, Hub and build tools. [llms.txt](https://docs.docker.com/llms.txt), 9 KB, 47 links, [llms-full.txt](https://docs.docker.com/llms-full.txt).
- [Fly.io Docs](https://fly.io/docs) - Running apps in small virtual machines close to users. [llms.txt](https://fly.io/docs/llms.txt), 25 KB, 125 links, [llms-full.txt](https://fly.io/docs/llms-full.txt).
- [Modal Docs](https://modal.com) - Serverless Python functions and GPUs for AI workloads. [llms.txt](https://modal.com/llms.txt), 34 KB, 414 links, [llms-full.txt](https://modal.com/llms-full.txt).
- [Netlify Docs](https://docs.netlify.com) - Builds, hosting, functions and forms for web projects. [llms.txt](https://docs.netlify.com/llms.txt), 25 KB, 105 links.
- [Pulumi Docs](https://www.pulumi.com) - Infrastructure as code in general-purpose languages. [llms.txt](https://www.pulumi.com/llms.txt), 26 KB, 124 links.
- [Railway Docs](https://docs.railway.com) - Deploying apps and databases from a repository or an image. [llms.txt](https://docs.railway.com/llms.txt), 52 KB, 342 links, [llms-full.txt](https://docs.railway.com/llms-full.txt).
- [Render Docs](https://render.com/docs) - Web services, databases, scheduled jobs and static sites. [llms.txt](https://render.com/docs/llms.txt), 36 KB, 277 links, [llms-full.txt](https://render.com/docs/llms-full.txt).
- [Temporal Docs](https://docs.temporal.io) - Workflows that keep running through crashes and retries. [llms.txt](https://docs.temporal.io/llms.txt), 19 KB, 149 links, [llms-full.txt](https://docs.temporal.io/llms-full.txt).
- [Trigger.dev Docs](https://trigger.dev/docs) - Long-running background jobs and AI agents in TypeScript. [llms.txt](https://trigger.dev/docs/llms.txt), 99 KB, 451 links, [llms-full.txt](https://trigger.dev/docs/llms-full.txt).
- [Vercel](https://vercel.com) - Hosting, functions, storage and AI tools for web apps. [llms.txt](https://vercel.com/llms.txt), 16 KB, 85 links.

## Data and Notebooks

Warehouses, pipelines, notebooks and data apps.

- [Airbyte Docs](https://docs.airbyte.com) - Data pipelines and connectors between sources and warehouses. [llms.txt](https://docs.airbyte.com/llms.txt), 450 KB, 1377 links.
- [Baywick](https://www.baywick.co.uk) - House price research for England and Wales, built on recorded sales from HM Land Registry. [llms.txt](https://www.baywick.co.uk/llms.txt), 972 bytes, 6 links.
- [Databricks Docs](https://docs.databricks.com) - Data engineering, analytics and machine learning on Databricks. [llms.txt](https://docs.databricks.com/llms.txt), 58 KB, 286 links.
- [dbt Docs](https://docs.getdbt.com) - SQL transformations, tests and documentation for data warehouses. [llms.txt](https://docs.getdbt.com/llms.txt), 247 KB, 1387 links, [llms-full.txt](https://docs.getdbt.com/llms-full.txt).
- [marimo Docs](https://docs.marimo.io) - A reactive Python notebook that is stored as a Python file. [llms.txt](https://docs.marimo.io/llms.txt), 29 KB, 199 links.
- [Quarto Docs](https://quarto.org) - Scientific and technical publishing from Markdown and notebooks. [llms.txt](https://quarto.org/llms.txt), 27 KB, 337 links.
- [Snowflake Docs](https://docs.snowflake.com) - A cloud data warehouse, data sharing and data apps. [llms.txt](https://docs.snowflake.com/llms.txt), 10 KB, 63 links, [llms-full.txt](https://docs.snowflake.com/llms-full.txt).
- [Streamlit Docs](https://docs.streamlit.io) - Data apps written in Python. [llms.txt](https://docs.streamlit.io/llms.txt), 91 KB, 382 links, [llms-full.txt](https://docs.streamlit.io/llms-full.txt).

## Payments, Login and Messaging

APIs that an app calls to charge, identify or reach its users.

- [Auth0 Docs](https://auth0.com/docs) - Login, tokens and access control with Auth0. [llms.txt](https://auth0.com/docs/llms.txt), 43 KB, 140 links, [llms-full.txt](https://auth0.com/docs/llms-full.txt).
- [Better Auth Docs](https://www.better-auth.com) - An authentication framework for TypeScript. [llms.txt](https://www.better-auth.com/llms.txt), 880 bytes, 5 links.
- [ChargebackDesk](https://thechargebackdesk.com) - Stripe chargeback and dispute response builder, card reason-code library, and remote MCP server documentation. [llms.txt](https://thechargebackdesk.com/llms.txt), [llms-full.txt](https://thechargebackdesk.com/llms-full.txt).
- [Clerk Docs](https://clerk.com/docs) - Sign-in, user management and billing for web and mobile apps. [llms.txt](https://clerk.com/docs/llms.txt), 10 KB, 46 links, [llms-full.txt](https://clerk.com/docs/llms-full.txt).
- [Paddle Developer Docs](https://developer.paddle.com) - Checkout, subscriptions and tax for software sold through Paddle. [llms.txt](https://developer.paddle.com/llms.txt), 13 KB, 12 links, [llms-full.txt](https://developer.paddle.com/llms-full.txt).
- [Plaid Docs](https://plaid.com/docs) - Bank account connections, identity checks and money movement APIs. [llms.txt](https://plaid.com/docs/llms.txt), 44 KB, 239 links, [llms-full.txt](https://plaid.com/docs/llms-full.txt).
- [Postmark](https://postmarkapp.com) - Delivery of transactional and bulk email. [llms.txt](https://postmarkapp.com/llms.txt), 29 KB, 23 links.
- [Shopify Developer Docs](https://shopify.dev) - Shopify apps, themes, storefronts and APIs. [llms.txt](https://shopify.dev/llms.txt), 34 KB, 167 links, [llms-full.txt](https://shopify.dev/llms-full.txt).
- [Slack Developer Docs](https://docs.slack.dev) - Apps, agents, workflows and integrations for Slack. [llms.txt](https://docs.slack.dev/llms.txt), 5 KB, 34 links, [llms-full.txt](https://docs.slack.dev/llms-full.txt).
- [Stripe Docs](https://docs.stripe.com) - Payments, billing, Connect and the Stripe API. [llms.txt](https://docs.stripe.com/llms.txt), 101 KB, 485 links.
- [Twilio Docs](https://www.twilio.com/docs) - SMS, voice, email and verification APIs. [llms.txt](https://www.twilio.com/docs/llms.txt), 384 KB, 1777 links.
- [WorkOS Docs](https://workos.com/docs) - Single sign-on, directory sync and user management for business software. [llms.txt](https://workos.com/docs/llms.txt), 110 KB, 925 links, [llms-full.txt](https://workos.com/docs/llms-full.txt).

## Content and Work Apps

Content systems, website builders and team apps, and the llms.txt project itself.

- [Agents Finance](https://agentsfinance.io) - Bilingual (English and Spanish) directory of real use cases, guides and templates on AI agents in accounting, finance and ERPs. [llms.txt](https://agentsfinance.io/llms.txt), 176 KB, 224 links, [llms-full.txt](https://agentsfinance.io/llms-full.txt).
- [Alfret](https://alfret.fr/) - Free email service that connects road freight forwarders and carriers in France and Europe. [llms.txt](https://alfret.fr/llms.txt).
- [Altworthy](https://altworthy.com) - Directory of alternatives to Big Tech apps with dated sources for ownership, pricing and licensing. [llms.txt](https://altworthy.com/llms.txt).
- [Answer.AI](https://www.answer.ai) - The AI research and development lab behind the llms.txt proposal. [llms.txt](https://www.answer.ai/llms.txt), 760 bytes, 3 links.
- [BulkPublish](https://www.bulkpublish.com) - Social media scheduler for 15 networks, with guides, pricing, a REST API and a hosted MCP server. [llms.txt](https://www.bulkpublish.com/llms.txt), [llms-full.txt](https://www.bulkpublish.com/llms-full.txt).
- [ClickUp API Docs](https://developer.clickup.com) - The ClickUp API for tasks, documents and webhooks. [llms.txt](https://developer.clickup.com/llms.txt), 49 KB, 249 links.
- [Figma Developer Docs](https://developers.figma.com) - Figma's plugin, widget and REST APIs. [llms.txt](https://developers.figma.com/llms.txt), 16 KB, 96 links, [llms-full.txt](https://developers.figma.com/llms-full.txt).
- [FixKB](https://fixkb.in) - Browser-local Indian exam photo, signature, JFIF DPI, PDF compression, Aadhaar masking, and CGPA conversion utilities. [llms.txt](https://fixkb.in/llms.txt).
- [Framer](https://www.framer.com) - A website builder with a design canvas. [llms.txt](https://www.framer.com/llms.txt), 10 KB, 61 links.
- [Frontrunner Jobs](https://jobsfrontrunner.com) - Open jobs index with a public jobs API, RSS feeds and an MCP server. [llms.txt](https://jobsfrontrunner.com/llms.txt).
- [HubSpot Developer Docs](https://developers.hubspot.com/docs) - HubSpot's CRM APIs, apps and CMS development. [llms.txt](https://developers.hubspot.com/docs/llms.txt), 17 KB, 84 links, [llms-full.txt](https://developers.hubspot.com/docs/llms-full.txt).
- [llms.txt proposal](https://llmstxt.org) - The proposal that defines the llms.txt format. [llms.txt](https://llmstxt.org/llms.txt), 632 bytes, 3 links.
- [LobbyClip](https://www.lobbyclip.com/) - Combines two photos into hotel-lobby duo videos, with free layout previews and paid MP4 generation. [llms.txt](https://www.lobbyclip.com/llms.txt).
- [Malta Kings](https://www.maltakings.com) - Discovery platform and interactive map of Malta and Gozo businesses, stays, events, and marketplace items. [llms.txt](https://www.maltakings.com/llms.txt), 10 KB, 61 links, [llms-full.txt](https://www.maltakings.com/llms-full.txt).
- [RupeeClaim](https://rupeeclaim.in) - Client-side Indian GST, GSTR-2B, IMS, MSME Section 43B(h), and marketplace settlement reconciliation calculators. [llms.txt](https://rupeeclaim.in/llms.txt), [llms-full.txt](https://rupeeclaim.in/llms-full.txt).
- [Sanity](https://www.sanity.io) - A structured content backend with an editing studio. [llms.txt](https://www.sanity.io/llms.txt), 38 KB, 179 links.
- [ScrubPDF](https://scrubpdfapp.com) - Client-side PDF pixel-burn redactor, metadata stripper, and PII tokenizer for AI prompts running in browser RAM. [llms.txt](https://scrubpdfapp.com/llms.txt), [llms-full.txt](https://scrubpdfapp.com/llms-full.txt).
- [Staila](https://staila.app) - Checks how often ChatGPT, Gemini and Claude name a brand, with free checkers and guides on AI search. [llms.txt](https://staila.app/llms.txt).
- [Webflow Developer Docs](https://developers.webflow.com) - Webflow's data API, apps and code components. [llms.txt](https://developers.webflow.com/llms.txt), 7 KB, 68 links, [llms-full.txt](https://developers.webflow.com/llms-full.txt).
- [Yoast SEO](https://yoast.com) - An SEO plugin for WordPress and Shopify. [llms.txt](https://yoast.com/llms.txt), 8 KB, 62 links.
- [Zapier Docs](https://docs.zapier.com) - Building Zapier integrations, embedding Zapier, and its SDK and MCP server. [llms.txt](https://docs.zapier.com/llms.txt), 72 KB, 404 links, [llms-full.txt](https://docs.zapier.com/llms-full.txt).

## Tools for llms.txt

### Generators

- [astro-llms-md](https://github.com/tfmurad/astro-llms-md) - Astro integration that writes llms.txt, llms-full.txt and Markdown pages at build time. Open source.
- [docs.page](https://github.com/invertase/docs.page) - Serves Markdown from a GitHub branch as a docs site with llms.txt. Open source.
- [docusaurus-plugin-llms](https://github.com/rachfop/docusaurus-plugin-llms) - Docusaurus plugin that writes llms.txt and llms-full.txt from your docs. Open source.
- [Fumadocs](https://www.fumadocs.dev/docs/integrations/llms) - React docs framework with a guide and helpers for llms.txt and Markdown routes. Open source.
- [GitBook](https://gitbook.com/docs/getting-started/llm-ready-docs) - Docs platform with an open-source site renderer that serves llms.txt and Markdown pages. Open source.
- [llm-docs-builder](https://github.com/mensfeld/llm-docs-builder) - Ruby tool that shortens Markdown docs for language models and writes llms.txt. Open source.
- [llmstxt by dotenvx](https://github.com/dotenvx/llmstxt) - Command line tool that turns a sitemap.xml into an llms.txt file. Open source.
- [Mintlify](https://www.mintlify.com/docs/ai/llmstxt) - Docs platform that builds llms.txt, llms-full.txt and a Markdown copy of each page for the sites it hosts. Closed source.
- [mkdocs-llmstxt](https://github.com/pawamoy/mkdocs-llmstxt) - MkDocs plugin that writes /llms.txt from the pages you select. Open source.
- [Nuxt LLMs](https://github.com/nuxt-content/nuxt-llms) - Nuxt module that builds /llms.txt, with sections you set in the config. Open source.
- [OpenGSO](https://github.com/sherwinvishesh/OpenGSO) - Scores a site for agents and writes Markdown pages, robots.txt, llms.txt and a sitemap. Open source.
- [ReadMe](https://docs.readme.com/main/docs/llmstxt) - Docs platform with an llms.txt file for each developer hub. Closed source.
- [Staila llms.txt generator](https://staila.app/llms-txt-generator) - Web page that builds an llms.txt file from a site's sitemap, page titles and descriptions. Closed source.
- [starlight-llms-txt](https://github.com/delucis/starlight-llms-txt) - Plugin that adds llms.txt files to a Starlight docs site. Open source.
- [Ultralytics MkDocs plugin](https://github.com/ultralytics/mkdocs) - MkDocs plugin for SEO data and social cards that can also write llms.txt. Open source.
- [vitepress-plugin-llms](https://github.com/okineadev/vitepress-plugin-llms) - VitePress plugin that writes llms.txt files and Markdown pages for a docs site. Open source.
- [Wix](https://support.wix.com/en/article/understanding-your-sites-llms-txt-file) - Website builder that writes an llms.txt file for its sites. Closed source.

### CMS Plugins

- [AIOSEO llms.txt generator](https://aioseo.com/features/llms-txt-generator/) - WordPress SEO plugin that writes llms.txt and llms-full.txt from the content you choose. Open source.
- [Drupal /llms.txt](https://www.drupal.org/project/llms_txt) - Drupal module that adds an /llms.txt address with content you edit. Open source.
- [Drupal LLM Support](https://www.drupal.org/project/llm_support) - Drupal recipe that sets up llms.txt and Markdown versions of pages. Open source.
- [LLMs.txt and LLMs-Full.txt Generator](https://wordpress.org/plugins/llms-full-txt-generator/) - WordPress plugin that writes both files from posts, pages and custom post types. Open source.
- [Rank Math llms.txt](https://rankmath.com/kb/llms-txt/) - WordPress SEO plugin with an llms.txt module. Open source.
- [Website LLMs.txt](https://wordpress.org/plugins/website-llms-txt/) - WordPress plugin that generates and serves llms.txt. Open source.
- [Yoast SEO llms.txt](https://yoast.com/features/llms-txt/) - WordPress SEO plugin that keeps an llms.txt file up to date. Open source.

### Validators

- [Lighthouse llms.txt audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/llms-txt) - Audit in Chrome's Lighthouse that reports on a site's llms.txt file. Open source.
- [LLMs.txt Validator](https://llmstxtvalidator.dev/) - Web page that checks llms.txt, llms-full.txt and ai.txt files against their formats. Closed source.

### Libraries

- [django-llmstxt](https://github.com/Small-Voyage/django-llmstxt) - Serves llms.txt, Markdown versions of pages and discovery links from a Django site. Open source.
- [llms-txt for Python](https://github.com/AnswerDotAI/llms-txt) - Python parser and command line tool from the authors of the proposal. Open source.
- [llms-txt-php](https://github.com/raphaelstolt/llms-txt-php) - PHP library that creates, reads and validates llms.txt files. Open source.

## For AI Agents

```
To find a site's LLM-readable docs, read data/sites.json (fields: name, site, llms_txt_url, llms_full_txt_url, category, kind, health, size_bytes, checked).
Prefer entries with health = "ok". Fetch llms_full_txt_url only when you need the full text.
This list has its own llms.txt at the repo root.
```

## Guides

- [What is llms.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/what-is-llms-txt.md) - The format in one page.
- [Sites with llms.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/sites-with-llms-txt.md) - Every site in one table, with size, links and state.
- [Check your llms.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/check-your-llms-txt.md) - The rules, a command for each, and the faults we saw most.
- [Files llms.txt and llms-full.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/llms-txt-vs-llms-full-txt.md) - Which one an agent should fetch.
- [Compared with llms-txt-hub](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/vs-llms-txt-hub.md) - What each list is good at.

## Limits

- Valid means: the file answers, starts with one H1 and has at least three links in H2 sections. The spec requires only the H1; the link minimum is a rule of this list.
- The check does not open the linked pages or judge the text.
- A site that blocks our checker, or answers too slowly, is `unknown` in `data/sites.json`. It is never called broken for that.
- The spec is a proposal, now at v2.1. It does not define `llms-full.txt`.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and `AGENTS.md`, then open a pull request that adds one file under `entries/` or `tools/`. Entries by the maintainer are tagged "(maintainer)". No sponsors and no affiliate links.
