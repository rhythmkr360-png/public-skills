---
name: game-engagement-design
description: Design or audit why players start, keep playing, and return to a game. Use for game psychology, puzzle hooks, onboarding, difficulty pacing, mastery, curiosity, and progression. Focus on the player experience rather than engine implementation or ad optimization.
---

# Game Engagement Design

Identify the enjoyable decision the player makes repeatedly and the reason they would want to make it again. Read [the source notes](references/player-motivation.md) for the evidence and puzzle design examples behind these checks.

## Review a real play sequence

- Trace launch, first meaningful decision, first success, first setback, clear, and the first action on the next board. Use real gameplay or mark unobserved steps as hypotheses.
- At the first setback, distinguish a reasoning mistake from a missed tap, unclear feedback, or a challenge the game did not teach. Fix the source of friction before adding rewards.
- Identify what the next puzzle asks the player to notice or plan that the previous one did not. If only size or density changes, try a different dependency pattern, a surprising order, or a short breather.
- Check that the player can see a plausible next move, understand what their action changed, and decide when to ask for help, retry, or stop. Compare beginners and experienced players before assuming one difficulty curve suits both.

Read [player psychology](references/player-psychology.md) when diagnosing tutorial transfer, visual crowding, novelty, streak breaks, or what a playtest should measure.

## Design an experiment

Choose a concrete moment and state the expected player behavior. For example, test a short board where an apparently blocked group can be freed by one edge tile, then reuse the idea in a denser arrangement. A failed attempt should teach something the player can use on their next try.

Choose one main signal that reflects the intended benefit, such as first successful move, clear rate at a known sticking point, or the fraction of players who make a meaningful move on the next level. For automatic transitions, a level-start event alone does not show that a player chose to keep playing. Watch for excess retries, skips, or exits so a longer session does not hide more frustration. Use existing authorized data or observed playtests, and label untested ideas as hypotheses.

Report the current loop, the strongest observed friction, one or two changes to try, and what evidence would support or disconfirm each change. Keep product decisions separate from generic advice.

See [original sources](references/original-sources.md) for the author and publisher copies.
