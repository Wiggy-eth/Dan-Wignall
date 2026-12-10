# Vendored skills

These skills are copied from outside projects so they work in every Claude Code session on this repo, including
cloud sessions that don't load account plugins. Each folder keeps its upstream MIT `LICENSE`.

| Skill | Source | License |
| --- | --- | --- |
| `ponytail` | [Wiggy-eth/ponytail](https://github.com/Wiggy-eth/ponytail) (fork of DietrichGebert/ponytail) at `2f9ecb8` | MIT, (c) 2026 DietrichGebert |
| `ponytail-debt` | same | same |
| `unslop` | [michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude) v0.9.185 at `57e5f8d` | MIT, (c) 2026 Lauren Tan, (c) 2026 Michael Denyer |
| `create-verification-skill` | same | same |
| `maintain-verification-skill` | same | same |

Changes from upstream:

- `ponytail`: the description no longer says "use on any coding task", so it runs when asked for (`/ponytail`,
  "simplest solution", "yagni", complaints about bloat) instead of on every task.
- `create-verification-skill` and `maintain-verification-skill`: removed the lines that point other agents (Codex,
  Copilot, Muse, Antigravity, Freehand) at pstack's `poteto-mode` router, which is not copied here.

Left out on purpose: pstack's `poteto-mode` router and its startup hook, and Ponytail's always-on hooks, because they
steer every task. To update a skill, copy the upstream folder again
and re-apply the changes above.
