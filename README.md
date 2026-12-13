## Anmol Bhardwaj

I work on the reliability of AI agents: the layer between the model and the user's machine, where sessions, credentials, updates, voice and sandboxes break in ways evals don't catch. Most of that work lands upstream, in [OpenClaw](https://github.com/openclaw/openclaw), [Paradev](https://github.com/ParadevAI/Paradev), [Agent Orchestrator](https://github.com/OrchestratorInc/agent-orchestrator), [Orca](https://github.com/stablyai/orca) and [opencode](https://github.com/anomalyco/opencode).

I also write concurrent Rust.

### Projects

**[AgentGauge](https://github.com/anmol0b/AgentGauge)** — Benchmarks coding agents on real bug fixes from your own codebase, in Docker sandboxes. Reports pass rate, cost and latency with confidence intervals.

**[parkring](https://github.com/anmol0b/parkring)** — Bounded MPMC channels, a work-stealing deque and a thread pool for Rust, with futex parking. Verified with loom, Miri, fuzzing and ThreadSanitizer.

**[OpenClaw Templates](https://github.com/anmol0b/openclaw-templates)** — Nine engineering workflows for OpenClaw on ClawHub: PR and CI triage, security alert review, release notes. Every GitHub write waits for approval.

Also on Solana: [Trezo](https://github.com/Elyndor-Labs/Trezo-Ai) and [Sentinel](https://github.com/anmol0b/Sentinel).

### Upstream work

**OpenClaw** — credited in 15 releases, [2026.10.8](https://github.com/openclaw/openclaw/releases/tag/v2026.10.8) through [2026.12.8](https://github.com/openclaw/openclaw/releases/tag/v2026.12.8) · [all merged PRs](https://github.com/openclaw/openclaw/pulls?q=is%3Apr+author%3Aanmol0b+is%3Amerged)

- Credentials and secrets survive in-place updates, failed config saves and Tailscale changes, and tokens are no longer written in plaintext ([#187000](https://github.com/openclaw/openclaw/pull/187000), [#187734](https://github.com/openclaw/openclaw/pull/187734), [#187664](https://github.com/openclaw/openclaw/pull/187664), [#201428](https://github.com/openclaw/openclaw/pull/201428))
- iMessage keeps its Automation grant across app updates ([#186107](https://github.com/openclaw/openclaw/pull/186107))
- macOS Talk resumes listening after a mid-reply pause ([#216214](https://github.com/openclaw/openclaw/pull/216214), [#216392](https://github.com/openclaw/openclaw/pull/216392))
- Android retries TLS timeouts and stops reconnecting to a Gateway that never connected ([#192394](https://github.com/openclaw/openclaw/pull/192394), [#194782](https://github.com/openclaw/openclaw/pull/194782))

**Paradev** — subagent state no longer flips back to running ([#10317](https://github.com/ParadevAI/Paradev/pull/10317)); resumed chats keep reasoning effort and fast mode across updates ([#10304](https://github.com/ParadevAI/Paradev/pull/10304)); the repo picker fails fast when `gh` stalls ([#9492](https://github.com/ParadevAI/Paradev/pull/9492))

**Agent Orchestrator** — reaps a session's Docker containers when it ends ([#3153](https://github.com/OrchestratorInc/agent-orchestrator/pull/3153)); detects a wedged updater network stack ([#3700](https://github.com/OrchestratorInc/agent-orchestrator/pull/3700))

**Orca** — completes worktree deletes Git left half-done ([#33209](https://github.com/stablyai/orca/pull/33209)); resolves the right worktree from outside it ([#38086](https://github.com/stablyai/orca/pull/38086))

**opencode** — contains plugin output that rendered as bare text in the TUI ([#58144](https://github.com/anomalyco/opencode/pull/58144))

**networking** — TCP timestamps for RTT and PAWS ([#23](https://github.com/cb7chaitanya/networking/pull/23)); SYN backlog and flood protection ([#18](https://github.com/cb7chaitanya/networking/pull/18))

Maintainers have also landed my commits in their own PRs: OpenClaw [#200303](https://github.com/openclaw/openclaw/pull/200303), [#200300](https://github.com/openclaw/openclaw/pull/200300), [#212738](https://github.com/openclaw/openclaw/pull/212738), [#212712](https://github.com/openclaw/openclaw/pull/212712), [#212736](https://github.com/openclaw/openclaw/pull/212736), [#212725](https://github.com/openclaw/openclaw/pull/212725), [#212703](https://github.com/openclaw/openclaw/pull/212703).

---

[anmol0b.xyz](https://anmol0b.xyz) · [X](https://twitter.com/anmol0b) · [LinkedIn](https://www.linkedin.com/in/anmol0b/) · [Email](mailto:anmolbhardwajinv@gmail.com)
