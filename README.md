# Hi, I'm Anmol 👋

Software engineer in India. I fix reliability bugs in AI agent tools and write concurrent Rust.

My merged fixes ship in [OpenClaw](https://github.com/openclaw/openclaw), [Paradev](https://github.com/ParadevAI/Paradev), [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator), [Orca](https://github.com/stablyai/orca) and [opencode](https://github.com/anomalyco/opencode). OpenClaw credits me in the release notes of 15 releases, from [2026.10.8](https://github.com/openclaw/openclaw/releases/tag/v2026.10.8) to [2026.12.8](https://github.com/openclaw/openclaw/releases/tag/v2026.12.8).

## 🔧 What I'm building

- **[parkring](https://github.com/anmol0b/parkring)**: bounded MPMC channels and queues, a work-stealing deque and a thread pool for Rust. Futex parking, checked with loom, Miri, fuzzing and ThreadSanitizer.
- **[AgentGauge](https://github.com/anmol0b/AgentGauge)**: benchmark AI coding agents on real bug-fix tasks from your own codebase, in Docker sandboxes, with pass rates, cost, latency and confidence intervals.
- **[OpenClaw Templates](https://github.com/anmol0b/openclaw-templates)**: nine engineering Templates for OpenClaw, published on ClawHub: issue and PR triage, CI failure triage, dependency and security alert review, release notes and stale-work cleanup. Every GitHub write needs your OK.

I also build on Solana: [Trezo](https://github.com/Elyndor-Labs/Trezo-Ai), an onchain treasury for SaaS companies, and [Sentinel](https://github.com/anmol0b/Sentinel), a governance risk oracle for DAOs.

## 🦞 Open source

**[OpenClaw](https://github.com/openclaw/openclaw)**

- [#187000](https://github.com/openclaw/openclaw/pull/187000): the macOS app no longer quits with "Client credentials unavailable" after an in-place update
- [#201428](https://github.com/openclaw/openclaw/pull/201428): configure and onboarding no longer save channel tokens as plaintext
- [#186107](https://github.com/openclaw/openclaw/pull/186107): iMessage replies keep working after app updates, without re-granting Automation
- [#187734](https://github.com/openclaw/openclaw/pull/187734) / [#187664](https://github.com/openclaw/openclaw/pull/187664): the macOS app keeps secrets and Gateway auth when a config save fails or Tailscale exposure is turned off
- [#216214](https://github.com/openclaw/openclaw/pull/216214) / [#216392](https://github.com/openclaw/openclaw/pull/216392): macOS Talk listens again after you pause mid-reply and resume, and the Talk orb responds to clicks and drags again
- [#192394](https://github.com/openclaw/openclaw/pull/192394) / [#194782](https://github.com/openclaw/openclaw/pull/194782): Android offers retry on a TLS timeout and stops reconnecting to a Gateway that never connected
- [Full list →](https://github.com/openclaw/openclaw/pulls?q=is%3Apr+author%3Aanmol0b+is%3Amerged)

**[Paradev](https://github.com/ParadevAI/Paradev)**

- [#10317](https://github.com/ParadevAI/Paradev/pull/10317): a finished Claude subagent no longer shows as running again for up to 10 minutes
- [#10304](https://github.com/ParadevAI/Paradev/pull/10304): chats resumed after an app update keep their reasoning effort and fast mode
- [#9492](https://github.com/ParadevAI/Paradev/pull/9492): the repository picker fails with a clear message instead of loading for minutes when `gh` is slow

**[Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator)**

- [#3153](https://github.com/OrchestratorInc/agent-orchestrator/pull/3153): reap a session's Docker containers when it reaches a terminal state
- [#3700](https://github.com/OrchestratorInc/agent-orchestrator/pull/3700): detect a wedged updater network stack and nudge a restart

**[Orca](https://github.com/stablyai/orca)**

- [#33209](https://github.com/stablyai/orca/pull/33209): finish a worktree delete that Git left half-done on macOS and Linux
- [#38086](https://github.com/stablyai/orca/pull/38086): the CLI uses the terminal's worktree when cwd is outside every worktree

**Elsewhere**

- [networking](https://github.com/cb7chaitanya/networking): TCP timestamps for RTT and PAWS ([#23](https://github.com/cb7chaitanya/networking/pull/23)), SYN backlog and SYN flood protection ([#18](https://github.com/cb7chaitanya/networking/pull/18))
- [opencode](https://github.com/anomalyco/opencode/pull/58144): contain plugin slots and routes that render bare text in the TUI

Maintainers also landed some of my fixes in their own PRs, carrying my commits: OpenClaw [#200303](https://github.com/openclaw/openclaw/pull/200303), [#200300](https://github.com/openclaw/openclaw/pull/200300), [#212738](https://github.com/openclaw/openclaw/pull/212738), [#212712](https://github.com/openclaw/openclaw/pull/212712), [#212736](https://github.com/openclaw/openclaw/pull/212736), [#212725](https://github.com/openclaw/openclaw/pull/212725) and [#212703](https://github.com/openclaw/openclaw/pull/212703).

## 📫 Links

[Website](https://anmol0b.xyz) · [Twitter](https://twitter.com/anmol0b) · [LinkedIn](https://www.linkedin.com/in/anmol0b/) · [Email](mailto:anmolbhardwajinv@gmail.com)
