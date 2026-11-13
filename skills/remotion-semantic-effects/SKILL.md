---
name: remotion-semantic-effects
description: Build or revise editable Remotion semantic motion graphics for talking-head videos, tutorials, commercial explainers, and AI tool demos. Use when an agent must understand speech meaning, create non-template visual effects, provide Chinese-only or Chinese-English bilingual captions, protect faces and gestures, expose every effect in a Review timeline, and wait for approval before rendering.
---

# Remotion Semantic Effects

## Routing guard

If `remotion-semantic-effects-pro` is installed, defer to it for every request described as current, latest, paid, production, or default. Use this basic Skill only when the user explicitly asks to test the public/free prompt or explicitly chooses the basic workflow. Never let this similarly named Skill silently replace the Pro workflow.

Build the editable Review timeline first. Treat the approved Review state as the only source of truth for Final.

## Start safely

1. Read the project `AGENTS.md`, local Remotion instructions, and existing template guide.
2. Inspect git status and current compositions. Preserve user changes and the current best version.
3. Read source resolution, frame rate, duration, codec, video bitrate, audio parameters, and rotation metadata.
4. Obtain timecoded speech. Inspect representative frames for each semantic segment.
5. Create a new Review/Final pair or a recoverable version. Never overwrite the accepted baseline.
6. Do not render, export, or create review movies until the user explicitly approves the final timeline.

## Model meaning before styling

For every candidate segment, write: “What should the viewer understand after this line?”

Classify its relation as `parallel`, `sequence`, `progress`, `compare`, or `evidence`. Classify each item as `neutral`, `tech`, `success/growth`, `money/result`, or `risk/warning`.

Do not infer semantic color from array index, first/last position, or visual balance. If a card merely repeats the caption, remove it or rewrite it as a viewpoint, structure, result, or proof.

Read [references/semantic-visual-contract.md](references/semantic-visual-contract.md) before designing or changing motion graphics.

## Build adaptive visuals

- Prefer open typography for topics and viewpoints: small English section label, short Chinese section name, solid bold Chinese headline, then local supporting objects.
- Do not wrap the whole topic in one large panel. Local nodes, screenshots, charts, and evidence may use their own borders, dark fills, shadows, or rounded corners.
- Use real screenshots and interfaces as evidence only when they remain readable.
- Re-evaluate face, body, hands, microphone, product, source captions, and empty space for every shot.
- Never automatically shrink the speaker into a corner. Use picture-in-picture only when explicitly requested or semantically necessary.
- Add one primary visual object at a time. Trigger it on the actual keyword, action, or semantic turn; do not distribute effects at fixed intervals.
- Keep parallel items equally readable after entrance. Show unfinished states only for genuine progress with visible progress evidence.

## Provide caption choices

Support exactly these language choices unless the user requests more:

- `zh`: Chinese only.
- `bilingual`: Chinese primary line plus smaller English translation.

Keep one cue list with shared timing and fields such as `{zh, en, focus, semanticRole}`. Do not maintain separate Chinese and bilingual time tables. If English is unavailable or unreliable, default to `zh`; never invent uncertain translation as fact.

Expose the choice through composition props when the project uses a validated Remotion schema, or register two clearly named Review compositions that use the same cue data and effect timing. Keep caption mode separate from language mode. Read [references/caption-language-contract.md](references/caption-language-contract.md) when implementing captions.

## Preserve editability

1. Keep source video/audio, captions, screen recordings, SFX, and semantic effects on separate tracks.
2. Declare each adjustable visual object as a named, static top-level `<Sequence layout="none">`.
3. Use numeric literal `from` and `durationInFrames` values in the Review composition so Studio exposes draggable timeline bars.
4. Wrap each Review visual in `DraggableReviewLayer` or an equivalent component with a stable layer ID, canvas drag, visible resize handle, persistence, and double-click reset.
5. Ensure Review and Final use the same semantic cue data, timing values, and layout defaults. Avoid parallel hand-maintained 30fps/60fps timing tables; prefer one project frame rate or a deterministic conversion source.
6. Treat browser storage as temporary Review state. Before Final, synchronize approved timing, `x/y`, and scale values back to source or shared configuration.
7. Keep Review-only handles and outlines out of Final.

## Review frame by frame

For every visual, inspect:

- frame before entrance;
- entrance midpoint;
- fully presented frame;
- stable reading state;
- frame before exit;
- frame after exit.

Also play through each transition and verify:

- no two primary objects enter together;
- no premature entrance or lingering exit;
- no obstruction of face, active hands, source subtitles, or key UI;
- no wrong success, warning, money, or progress implication;
- no unreadable low-opacity text;
- no large outer panel, generic system slogan, hollow watermark, or full-screen darkening;
- Chinese-only and bilingual captions both fit the safe area;
- Review and Final are driven by the same source data.

Run TypeScript checks and the project audit. If no project audit exists, run:

```bash
python scripts/audit_remotion_semantics.py path/to/active-composition.tsx
```

Fix failures at the semantic data or component level, then reopen Studio and inspect again.

## Deliver the Review

Open the Review composition and stop on a representative stable frame. Give the user:

- Review URL, frame number, and timecode;
- a concise list of changes and unresolved aesthetic judgments;
- controls: drag blue bar for start, drag its end for duration, drag canvas object for position, drag handle for scale, double-click to reset.

Render only after explicit approval. Before rendering, synchronize the approved timeline and canvas state and verify the Final composition.

## Portability

This folder uses a plain `SKILL.md` plus relative references and scripts. Copy the whole folder into another agent’s skill directory. Product-specific metadata under `agents/` is optional; agents that do not understand it can ignore it. Never assume an agent supports skills, browser control, or Remotion Studio—detect its available tools and preserve the same Review-first contract with the closest supported workflow.
