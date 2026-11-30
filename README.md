# AI Foundations & Recurrent-Diffusion Architecture — Narrated Slide Deck

An interactive, self-contained 13-slide HTML presentation with built-in neural TTS audio explanations, read-along captions, C code examples, and SVG architecture diagrams.

Built from [`data/ai_learning_handoff.json`](data/ai_learning_handoff.json) as a structured synthesis covering neural network foundations, training mechanics, recurrent-diffusion hybrid experiments, consciousness philosophy, and an 8-step C + ML learning roadmap.

## Live Demo

Once GitHub Pages is enabled on `main`, the deck is served directly at:
`https://sdefendre.github.io/ai-foundations-slides/`

## Running Locally

No build step or server required — just open `index.html` in any modern browser (keeping the `audio/` directory beside it):

```bash
git clone https://github.com/Sdefendre/ai-foundations-slides.git
cd ai-foundations-slides
open index.html
```

## Controls & Shortcuts

| Action | Shortcut / Control |
| --- | --- |
| Next / Previous slide | `→` / `←` or `Space` |
| Play / Pause TTS explanation | `N` (or click **▶ Explain**) |
| Toggle read-along captions | `T` (or click **Notes**) |
| Hands-free mode | Click **Auto: On** (auto-plays & auto-advances) |
| Playback speed | Click **1.0×** (`1.0× → 1.25× → 1.5× → 0.85×`) |
| Slide grid overview | `O` (or click **Grid**) |
| Fullscreen | `F` |
| Export to PDF | `P` (or click **PDF** → Save as PDF in landscape) |

## Slide Outline

1. **Title & Research Handoff** — Purpose, learner context, and C-first approach
2. **Deck Roadmap** — 6 chapters + separating architecture, objective, and decoding
3. **Foundations I** — Perceptron (1957), Sigmoid, and MLP with C snippets
4. **Foundations II** — Cellular Automata (Game of Life), CNNs, and AlexNet
5. **Foundations III** — RNN, Transformer, Diffusion, and Recurrent Transformer
6. **How Networks Learn** — 4-step training loop + single-neuron C example
7. **Architecture Hybrids** — RNN+Transformer, Pretrained→Diffusion, Pretrained→Recurrent, and Combined
8. **Experimental Benchmark Plan** — Candidate small models and 4-arm matched-compute comparison
9. **Case Study: Inkling 2 Mini *(Unverified)*** — Reported architecture diagram, specs, and verification caveats
10. **Inkling: Connections & 8 Proposed Research Gaps** — Conceptual links and proposed extensions
11. **Consciousness, Qualia & Epistemic Limits** — Hard problem, IIT/GWT/RPT, and epistemic boundaries
12. **Proposed Research Architecture *(Hypothetical)*** — 10-stage pipeline, ablation priorities, and risks
13. **Learning Roadmap** — 14 explored topics and 8 next milestones

> **Epistemic Note:** Claims regarding Inkling 2 Mini (Slides 9–10) are explicitly flagged as unverified and should be checked against primary sources. The proposed hybrid pipeline (Slide 12) is hypothetical and unvalidated.

## Regenerating TTS Audio

The 13 MP3 tracks in `audio/` were synthesized with [`edge-tts`](https://github.com/rany2/edge-tts) (`en-US-AndrewMultilingualNeural`). To customize or regenerate them:

```bash
rm -f audio/slide-*.mp3
uv run --with edge-tts python3 scripts/generate_narration.py
```

## License

[MIT](LICENSE)
