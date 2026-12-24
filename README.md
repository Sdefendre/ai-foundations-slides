# AI Foundations and Recurrent-Diffusion Architecture

A self-contained 13-slide HTML deck on neural network foundations, training mechanics, and recurrent-diffusion hybrid architectures. Each slide has narrated TTS audio, optional read-along captions, C code examples, and SVG diagrams.

**Live:** [sdefendre.github.io/ai-foundations-slides](https://sdefendre.github.io/ai-foundations-slides/)

## What it does

- **13 slides in one file.** All markup, styles, and scripts live in `index.html`. No build step, no frameworks, no external assets.
- **Narrated slides.** Each slide has an MP3 explanation in `audio/` and a transcript you can show as a caption drawer.
- **Presenter controls.** Keyboard navigation, hands-free auto-advance, playback speed, a slide grid overview, fullscreen, and print-to-PDF in landscape.
- **C-first material.** Single-neuron and training-loop examples in C, plus SVG architecture diagrams.

## Run locally

Nothing to install. Keep `audio/` next to `index.html`:

```bash
git clone https://github.com/Sdefendre/ai-foundations-slides.git
cd ai-foundations-slides
open index.html
```

The deck also runs from any static server if your browser is strict about local files:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Controls

| Action | Shortcut or control |
| --- | --- |
| Next / previous slide | `→` / `←`, `Space`, `PageDown` / `PageUp`, or the arrow buttons |
| First / last slide | `Home` / `End` |
| Play or pause narration | `N` or `A`, or click **▶ Explain** |
| Show or hide captions | `T`, or click **Notes** |
| Hands-free mode | Click **Auto: Off** to start narration and advance automatically. Click **Auto: On** to stop advancing. |
| Playback speed | Click the speed button: `1.0×` → `1.25×` → `1.5×` → `0.85×` |
| Slide grid overview | `O`, or click **Grid**. `Esc` closes it |
| Fullscreen | `F` |
| Export to PDF | `P`, or click **PDF**, then save as PDF in landscape |

### Check the presenter controls

Focus **Notes** with Tab, then press Space. The transcript should toggle without changing the slide. With focus on the slide background, Space should advance one slide.

To check auto-advance, turn Auto on and switch it off just as narration ends. The deck should stay on the same slide after the 900 ms pause.

For the automated check, run these commands from the repository root. The test uses a simulated end event and does not play audio.

```sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node tests/controls.cjs
```

If Chrome is already installed, skip the Chromium download and run `CHROME_CHANNEL=chrome node tests/controls.cjs` instead.

## Slide outline

1. **Title and research handoff**: purpose, learner context, C-first approach
2. **Deck roadmap**: 6 chapters, plus the split between architecture, objective, and decoding
3. **Foundations I**: perceptron (1957), sigmoid, MLP, with C snippets
4. **Foundations II**: cellular automata (Game of Life), CNNs, AlexNet
5. **Foundations III**: RNN, transformer, diffusion, recurrent transformer
6. **How networks learn**: the 4-step training loop and a single-neuron C example
7. **Architecture hybrids**: RNN plus transformer, pretrained to diffusion, pretrained to recurrent, combined
8. **Experimental benchmark plan**: candidate small models and a 4-arm matched-compute comparison
9. **Case study, Inkling 2 Mini (unverified)**: reported architecture, specs, and verification caveats
10. **Inkling connections and 8 proposed research gaps**: conceptual links and proposed extensions
11. **Consciousness, qualia, and epistemic limits**: the hard problem, IIT/GWT/RPT, and epistemic boundaries
12. **Proposed research architecture (hypothetical)**: 10-stage pipeline, ablation priorities, risks
13. **Learning roadmap**: 14 explored topics and 8 next milestones

Claims about Inkling 2 Mini (slides 9 and 10) are flagged in the deck as unverified and should be checked against primary sources. The pipeline on slide 12 is hypothetical and untested. Source notes are in [`data/ai_learning_handoff.json`](data/ai_learning_handoff.json).

## Regenerating narration

`scripts/generate_narration.py` writes `audio/slide-01.mp3` through `audio/slide-13.mp3` from the narration text in the script, using [`edge-tts`](https://github.com/rany2/edge-tts) with the `en-US-AndrewMultilingualNeural` voice. It also rewrites `audio/transcripts.json`.

The script skips any MP3 that already exists and is larger than 1 KB, so clear the old files first:

```bash
rm -f audio/slide-*.mp3
uv run --with edge-tts python3 scripts/generate_narration.py
```

Without `uv`, install the package and run the script directly:

```bash
pip install edge-tts
python3 scripts/generate_narration.py
```

The generator writes the MP3s and `audio/transcripts.json` from its narration list. The deck reads captions from its own `NARRATIONS` list in [index.html](index.html). When you change the wording, update both lists, regenerate the audio and transcript, then play the affected slides to check timing and captions.

## Structure

```text
ai-foundations-slides/
  index.html                     deck markup, styles, slide content, and controls
  audio/                         slide-01.mp3 to slide-13.mp3, plus transcripts.json
  data/ai_learning_handoff.json  source notes the deck was built from
  scripts/generate_narration.py  regenerates the MP3 tracks with edge-tts
  tests/controls.cjs             Playwright check for presenter keyboard and auto-advance controls
```

## Contributing

Issues and pull requests are welcome. If you edit a slide, keep the C snippets and diagram labels consistent with the surrounding text.

## License

[MIT](LICENSE) © Steve Defendre
