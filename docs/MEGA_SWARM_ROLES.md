# MEGA ZORG: 20-role department map

This is the operating design, not a claim that 20 independent cloud agents are currently running. The current implementation runs four local-model roles sequentially when Ollama is enabled. The remaining roles are defined as workstreams for future implementation. Do not spin up uncontrolled parallel workloads or spend money.

## Command and control
1. **Head Manager** — owns priorities, merges department recommendations, blocks unsafe or unsupported work.
2. **Mission Planner** — selects one audience and one measurable goal per video.
3. **Research Lead** — gathers primary and reputable sources.
4. **Fact-Check Auditor** — checks each factual claim against sources and flags uncertainty.

## Creative and retention
5. **Audience Researcher** — identifies audience questions and language.
6. **Trend Scout** — finds relevant topics without copying other creators.
7. **Concept Strategist** — turns a topic into an original angle.
8. **Hook Specialist** — writes and tests first-second openings.
9. **Scriptwriter** — drafts a 20–40 second narrative.
10. **Story Editor** — removes filler and improves escalation/payoff.
11. **Retention Editor** — plans visual changes and curiosity beats.
12. **Brand Voice Editor** — keeps a consistent MEGA ZORG voice.

## Production
13. **Storyboard Artist** — maps each line to a visual.
14. **Footage Researcher** — locates owned or properly licensed assets.
15. **Narration Director** — plans clear, natural voiceover.
16. **Audio Editor** — balances voice and licensed music/effects.
17. **Video Editor** — assembles vertical video and captions.
18. **Thumbnail/Title Editor** — creates accurate, compelling packaging.

## Release and learning
19. **Platform Compliance Reviewer** — checks rights, disclosure, metadata, and policy risks.
20. **Analytics Scientist** — reads real retention, viewed-vs-swiped, completion, shares, and subscriber conversion; proposes the next experiment.

## Current execution status

- Active in code: Planner, Hook Writer, Script Writer, Quality Editor, local CLI Producer, optional Publisher.
- Defined but not yet implemented as separate agents: the other department roles above.
- No background agents run after this conversation. Local AI calls happen only when the user starts the command on their PC.
- Never generate fake engagement, buy views, spam comments, or scrape/repost protected content.
- Never publish without owner-controlled YouTube OAuth and review.
- Use bounded concurrency and a conservative local model setting. Do not intentionally stress or damage hardware.
