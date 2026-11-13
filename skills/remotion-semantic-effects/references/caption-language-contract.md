# Caption language contract

## Keep language separate from animation

Use independent controls:

- `captionLanguage`: `zh` or `bilingual`.
- `captionMode`: project-specific animation such as `stable-sentence` or `dynamic-focus`.

Changing language must not change sentence timing. Changing animation mode must not create a second transcript.

## Shared cue model

Use one cue per spoken sentence:

```ts
type CaptionCue = {
  from: number;
  durationInFrames: number;
  zh: string;
  en?: string;
  focus?: string;
  semanticRole?: 'neutral' | 'tech' | 'success' | 'result' | 'warning';
};
```

Render Chinese from `zh`. In `bilingual`, render `zh` as the primary line and `en` as a smaller secondary line. If `en` is missing, fall back to Chinese-only for that cue and flag it for review.

## Layout

- Keep Chinese dominant and immediately readable.
- Make English smaller, lighter, and visually subordinate.
- Use a local dark support only as large as the caption needs.
- Avoid a tall full-width subtitle panel.
- Recheck face and hand clearance separately for both language choices.
- Keep both modes on the same draggable caption track when their safe position is shared; otherwise give each language composition its own saved position ID.

## Delivery choices

Prefer a schema-backed Studio dropdown when the project already uses Remotion input schemas. Otherwise register two compositions:

- `...ChineseReview`
- `...BilingualReview`

Both must import the same cues and the same effect timeline.
