# Hi, I'm Anmol 👋

Software engineer in India writing **Rust**, **Solana programs** and **AI agent tooling**.

Most of my open-source work is fixing bugs in AI agent tools: [OpenClaw](https://github.com/openclaw/openclaw), [Paradev](https://github.com/ParadevAI/Paradev), [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator), [Orca](https://github.com/stablyai/orca) and [opencode](https://github.com/anomalyco/opencode).

## 🔧 What I'm building

**Systems**

- **[parkring](https://github.com/anmol0b/parkring)**: bounded MPMC channels and queues, a work-stealing deque and a thread pool for Rust. Futex parking, checked with loom, Miri, fuzzing and ThreadSanitizer.
- **[redis-rust](https://github.com/anmol0b/redis-rust)**: a Redis server in Rust.

**Solana**

- **[Trezo](https://github.com/Elyndor-Labs/Trezo-Ai)**: onchain treasury for SaaS companies.
- **[Sentinel](https://github.com/anmol0b/Sentinel)**: governance risk oracle for Solana DAOs.
- **[Harvester](https://github.com/anmol0b/Harvester)**: permissionless yield claimer for tokenized real-world assets.
- **[P-Speed](https://github.com/anmol0b/p-speed)**: live compute-unit benchmarks for P-Token (SIMD-0266).
- **[Solana Programs](https://github.com/anmol0b/turbine-builder-assignments-Q1)**: vaults, escrow, NFTs and an AMM.

**AI**

- **[OpenClaw Templates](https://github.com/anmol0b/openclaw-templates)**: nine engineering Templates for OpenClaw, published on ClawHub: issue and PR triage, CI failure triage, dependency and security alert review, release notes and stale-work cleanup. Every GitHub write needs your OK.
- **[AgentGauge](https://github.com/anmol0b/AgentGauge)**: benchmark AI coding agents on real bug-fix tasks from your own codebase, in Docker sandboxes, with pass rates, cost, latency and confidence intervals.
- **[Traceify](https://github.com/anmol0b/Traceify)**: chat with any public X profile, using RAG over their tweets.
- **[VoxAI](https://github.com/anmol0b/VoxAI)**: end-to-end voice assistant pipeline.
- **[TailorTalk](https://github.com/anmol0b/tailorTalk)**: AI calendar booking assistant.
- **[BhashaBazaar](https://github.com/anmol0b/BhashaBazaar)**: translation for Indic languages.

## 🦞 Open source

**[OpenClaw](https://github.com/openclaw/openclaw)**: fixes across the macOS app, Templates, Android, Talk and the Gateway. Credited in the release notes of 10 releases, from [2026.10.8](https://github.com/openclaw/openclaw/releases/tag/v2026.10.8) to [2026.12.1](https://github.com/openclaw/openclaw/releases/tag/v2026.12.1). Selected:

- [#187000](https://github.com/openclaw/openclaw/pull/187000): the macOS app no longer quits with "Client credentials unavailable" after an in-place update
- [#186107](https://github.com/openclaw/openclaw/pull/186107): iMessage replies keep working after app updates, without re-granting Automation
- [#201428](https://github.com/openclaw/openclaw/pull/201428): configure and onboarding no longer save channel tokens as plaintext
- [#198803](https://github.com/openclaw/openclaw/pull/198803) / [#198727](https://github.com/openclaw/openclaw/pull/198727): an agent left behind by a blocked Template Add can be finished with Retry or resumed from the CLI
- [#183280](https://github.com/openclaw/openclaw/pull/183280): the macOS dashboard recovers after its web content process crashes
- [#187734](https://github.com/openclaw/openclaw/pull/187734) / [#187664](https://github.com/openclaw/openclaw/pull/187664): the macOS app keeps secrets and Gateway auth when a config save fails or Tailscale exposure is turned off
- [#192394](https://github.com/openclaw/openclaw/pull/192394) / [#194782](https://github.com/openclaw/openclaw/pull/194782): Android offers retry on a TLS timeout and stops reconnecting to a Gateway that never connected
- [#206609](https://github.com/openclaw/openclaw/pull/206609): Android Talk explains what to do when mic access is permanently denied, instead of doing nothing
- [#191950](https://github.com/openclaw/openclaw/pull/191950) / [#182919](https://github.com/openclaw/openclaw/pull/182919): Talk stops claiming cancelled work finished; the GPT-Live relay survives output arriving before mic input
- [Full list →](https://github.com/openclaw/openclaw/pulls?q=is%3Apr+author%3Aanmol0b+is%3Amerged)

**[Paradev](https://github.com/ParadevAI/Paradev)**

- [#10317](https://github.com/ParadevAI/Paradev/pull/10317): a finished Claude subagent no longer shows as running again for up to 10 minutes
- [#10308](https://github.com/ParadevAI/Paradev/pull/10308): managed skills survive when the Claude and agents skills folders are linked
- [#10304](https://github.com/ParadevAI/Paradev/pull/10304): chats resumed after an app update keep their reasoning effort and fast mode
- [#10307](https://github.com/ParadevAI/Paradev/pull/10307): Clear Status keeps ended agent bindings ended, so the resume offer stays
- [#9492](https://github.com/ParadevAI/Paradev/pull/9492): the repository picker fails with a clear message instead of loading for minutes when `gh` is slow

**[Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)**

- [#3153](https://github.com/OrchestratorInc/agent-orchestrator/pull/3153): reap a session's Docker containers when it reaches a terminal state
- [#3150](https://github.com/OrchestratorInc/agent-orchestrator/pull/3150): PR and review workflow actions in the command palette
- [#3700](https://github.com/OrchestratorInc/agent-orchestrator/pull/3700): detect a wedged updater network stack and nudge a restart
- [#3155](https://github.com/OrchestratorInc/agent-orchestrator/pull/3155) · [#3156](https://github.com/OrchestratorInc/agent-orchestrator/pull/3156) · [#2975](https://github.com/OrchestratorInc/agent-orchestrator/pull/2975) · [#2985](https://github.com/OrchestratorInc/agent-orchestrator/pull/2985) · [#3167](https://github.com/OrchestratorInc/agent-orchestrator/pull/3167): role-specific model config reaches Crush, Droid, Copilot, Kimi and agy

**[Orca](https://github.com/stablyai/orca)**

- [#38086](https://github.com/stablyai/orca/pull/38086): the CLI uses the terminal's worktree when cwd is outside every worktree
- [#33209](https://github.com/stablyai/orca/pull/33209): finish a worktree delete that Git left half-done on macOS and Linux
- [#33190](https://github.com/stablyai/orca/pull/33190): ACP agent exits report the exit code and signal, with stderr kept as a log detail
- [#31160](https://github.com/stablyai/orca/pull/31160): Copilot sessions show under their workspace, titled with the original prompt

**Elsewhere**

- [networking](https://github.com/cb7chaitanya/networking): TCP timestamps for RTT and PAWS ([#23](https://github.com/cb7chaitanya/networking/pull/23)), SYN backlog and SYN flood protection ([#18](https://github.com/cb7chaitanya/networking/pull/18))
- [opencode](https://github.com/anomalyco/opencode/pull/58144): contain plugin slots and routes that render bare text in the TUI
- [ossdotnow](https://github.com/collabute/ossdotnow/pull/167): project launch scheduling

**Co-authored**: merged PRs opened by maintainers or bots that carry my commits or build on my fix

- [openclaw#200303](https://github.com/openclaw/openclaw/pull/200303): release earlier Template-managed agents (carries my [#196338](https://github.com/openclaw/openclaw/pull/196338))
- [openclaw#200300](https://github.com/openclaw/openclaw/pull/200300): authorize new-agent rollback writes (carries my [#196054](https://github.com/openclaw/openclaw/pull/196054))
- [openclaw#180092](https://github.com/openclaw/openclaw/pull/180092): offer correction releases to the macOS updater (supersedes my [#177377](https://github.com/openclaw/openclaw/pull/177377))
- [openclaw#186271](https://github.com/openclaw/openclaw/pull/186271): no duplicate voice sends or false "sent" feedback on macOS (with roboclaw)
- [openclaw#186117](https://github.com/openclaw/openclaw/pull/186117): iMessage reports Automation failures after Gateway updates (with roboclaw)
- [openclaw#198444](https://github.com/openclaw/openclaw/pull/198444): repository refresh failures keep their Git diagnostics (with roboclaw)
- [openclaw#187478](https://github.com/openclaw/openclaw/pull/187478): catch empty typing avatars in remote-draft tests (with roboclaw)
- [openclaw#183706](https://github.com/openclaw/openclaw/pull/183706): goals created mid-turn keep running after delegated work
- [opencode#59144](https://github.com/anomalyco/opencode/pull/59144): macOS Cmd+Q finishes quitting after shutdown (builds on my diagnosis in [#58949](https://github.com/anomalyco/opencode/pull/58949))

**Merged PRs by project** (updated daily)

<!-- OSS:START -->
- [openclaw](https://github.com/openclaw/openclaw): 48 merged · 20 open
- [agent-orchestrator](https://github.com/OrchestratorInc/agent-orchestrator): 13 merged
- [orca](https://github.com/stablyai/orca): 6 merged · 1 open
- [Paradev](https://github.com/ParadevAI/Paradev): 5 merged · 10 open
- [networking](https://github.com/cb7chaitanya/networking): 3 merged · 1 open
- [ossdotnow](https://github.com/collabute/ossdotnow): 2 merged
- [opencode](https://github.com/anomalyco/opencode): 1 merged · 1 open
- [openclaw-enterprise](https://github.com/openclaw/openclaw-enterprise): 1 merged · 1 open
<!-- OSS:END -->

**Open PRs, in review** (updated daily)

<!-- OPEN:START -->
<details>
<summary>openclaw: 20 open</summary>

- [#210094](https://github.com/openclaw/openclaw/pull/210094): improve(memory): warn while a hung embedding batch blocks indexing
- [#210077](https://github.com/openclaw/openclaw/pull/210077): fix(llama-cpp): offer thinking levels for enable_thinking templates
- [#208273](https://github.com/openclaw/openclaw/pull/208273): fix(doctor): gateway-health lint misses unavailable plugins and warnings
- [#206888](https://github.com/openclaw/openclaw/pull/206888): fix(whatsapp): "Media failed." replies give no cause in the Gateway log
- [#206873](https://github.com/openclaw/openclaw/pull/206873): fix(talk): voice consult with no answer promises a follow-up
- [#206865](https://github.com/openclaw/openclaw/pull/206865): fix(talk): native Talk fails to speak replies over tts.maxTextLength
- [#206844](https://github.com/openclaw/openclaw/pull/206844): fix(voice-call): call stops answering the callee after a failed greeting
- [#206833](https://github.com/openclaw/openclaw/pull/206833): fix(voice-call): per-number TTS voice is ignored on streaming calls
- [#206832](https://github.com/openclaw/openclaw/pull/206832): fix(voice-call): second inbound caller is held forever while a call runs
- [#206831](https://github.com/openclaw/openclaw/pull/206831): fix(cli): infer tts voice-note example names a file it never writes
- [#206719](https://github.com/openclaw/openclaw/pull/206719): fix(android): a failed Talk reply disappears behind "Listening"
- [#206718](https://github.com/openclaw/openclaw/pull/206718): fix(android): Talk loops on "Speech error" when the speech language is unsupported
- [#206493](https://github.com/openclaw/openclaw/pull/206493): fix(voice-call): end the call when its STT session stops mid-call
- [#206490](https://github.com/openclaw/openclaw/pull/206490): fix(tts): explain when /tts latest skips a reply over the length limit
- [#206488](https://github.com/openclaw/openclaw/pull/206488): fix(talk): keep dictation running when an STT reconnect attempt fails
- [#206469](https://github.com/openclaw/openclaw/pull/206469): fix(ui): say HTTPS or localhost when the mic is unavailable on plain HTTP
- [#206452](https://github.com/openclaw/openclaw/pull/206452): fix(discord): log why a dropped voice session ended and rejoin autoJoin
- [#206077](https://github.com/openclaw/openclaw/pull/206077): fix(ios): stop showing Listening after Talk fails to restart capture
- [#205319](https://github.com/openclaw/openclaw/pull/205319): docs: show how to make local whisper.cpp detect the spoken language
- [#195175](https://github.com/openclaw/openclaw/pull/195175): fix(android): notify when an automation result is delivered

</details>

<details>
<summary>Paradev: 10 open</summary>

- [#10313](https://github.com/ParadevAI/Paradev/pull/10313): fix(plugins): track Codex MCP tables after Codex rewrites config.toml
- [#10311](https://github.com/ParadevAI/Paradev/pull/10311): fix(chat): keep a restarted chat running when Resume is clicked
- [#10310](https://github.com/ParadevAI/Paradev/pull/10310): fix(agent-setup): keep a user's tighter mode on managed config files
- [#10309](https://github.com/ParadevAI/Paradev/pull/10309): fix(plugins): quote dotted Codex MCP server names
- [#10298](https://github.com/ParadevAI/Paradev/pull/10298): fix(chat-runtime): open Codex chats at the workspace's real path
- [#10252](https://github.com/ParadevAI/Paradev/pull/10252): fix(agent-setup): stop OpenCode V2 reporting the V1 notify plugin as failed
- [#10251](https://github.com/ParadevAI/Paradev/pull/10251): fix(cli): ship the Codex and Pi ACP adapters with their own dependencies
- [#10249](https://github.com/ParadevAI/Paradev/pull/10249): fix(host-service): re-point a workspace after its worktree is moved
- [#10243](https://github.com/ParadevAI/Paradev/pull/10243): fix(host-service): recheck trustd when adopting a pty-daemon
- [#10241](https://github.com/ParadevAI/Paradev/pull/10241): fix(host-service): name the main checkout config a workspace inherits

</details>

<details>
<summary>opencode: 1 open</summary>

- [#63199](https://github.com/anomalyco/opencode/pull/63199): fix(core): keep files when a patch move only changes case

</details>

<details>
<summary>networking: 1 open</summary>

- [#51](https://github.com/cb7chaitanya/networking/pull/51): feat: distribute DNS cache and TCP service discovery via gossip

</details>

<details>
<summary>openclaw-enterprise: 1 open</summary>

- [#3273](https://github.com/openclaw/openclaw-enterprise/pull/3273): feat(console): follow the system dark appearance

</details>

<details>
<summary>orca: 1 open</summary>

- [#33519](https://github.com/stablyai/orca/pull/33519): fix(jira): find an issue by its bare number in Tasks → Jira

</details>
<!-- OPEN:END -->

## 📫 Links

[Website](https://anmol0b.xyz) · [Twitter](https://twitter.com/anmol0b) · [LinkedIn](https://www.linkedin.com/in/anmol0b/) · [Email](mailto:anmolbhardwajinv@gmail.com)
