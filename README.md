# ComfyUI H3 Single Frame Designer

A minimal ComfyUI custom node for preparing an editable prompt and generation dimensions for a short MiniMax H3 run.

It is designed to sit before your existing MiniMax H3 generation chain. It **does not** replace your UNET, CLIP, VAE, RefMod, sampler, scheduler, decoder, or upscaler.

## What the node outputs

- `prompt` — the exact text entered in the node. No hidden prompt suffix is added.
- `width` — generation width.
- `height` — generation height.
- `length` — number of H3 frames. Default: `5`.

The default prompt is initialized from the prompt used in the supplied workflow, but the field is fully editable in ComfyUI.

## Installation

Clone or copy this repository into:

```text
ComfyUI/custom_nodes/ComfyUI-H3-SingleFrameDesigner
```

Then restart ComfyUI.

The node appears under:

```text
H3 > Character Sheet > H3 Single Frame Designer
```

## Suggested first-stage wiring

```text
H3 Single Frame Designer
   prompt  ───────────────> MiniMaxH3ReferenceToVideo prompt
   width   ───────────────> MiniMaxH3ReferenceToVideo width
   height  ───────────────> MiniMaxH3ReferenceToVideo height
   length  ───────────────> MiniMaxH3ReferenceToVideo length

RefMod loader/apply ──────> your H3 model chain
MiniMaxH3ReferenceToVideo -> sampler -> VAE decode
VAE decode -> ImageFromBatch (batch_index 0, length 1)
```

For the first test, leave the H3 model/CLIP/VAE/RefMod/sampler settings from your working workflow unchanged. This isolates the test to the shorter generation path.

## Why this is separate from H3 Character Sheet Designer

The supplied H3 Character Sheet Designer package is currently version `1.5.4`. This node is intentionally independent so it does not overwrite or patch that installation. Once the single frontal-image stage is validated, it can be connected to the Character Sheet stage separately.

## Notes

- The node itself does not require a reference image.
- RefMod identity conditioning remains downstream in your existing model chain.
- `length=5` is the default, but it is exposed so you can test other short lengths without editing Python.
- The node does not automatically select a best frame. For the fast path, take frame `0` with `ImageFromBatch`.
- Use identity/likeness conditioning only when you have the right to use the source identity and imagery.
