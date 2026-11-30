import asyncio
import json
import os
from pathlib import Path
import edge_tts

VOICE = "en-US-AndrewMultilingualNeural"
RATE = "+0%"

OUT_DIR = Path(__file__).resolve().parent.parent / "audio"
OUT_DIR.mkdir(parents=True, exist_ok=True)

NARRATIONS = [
    # Slide 1
    (
        "Welcome to the AI Foundations and Recurrent-Diffusion Architecture handoff deck. "
        "The goal here is to carry forward your learning and architecture research without losing any of the core ideas, analogies, or open questions. "
        "Because you're learning C and linear algebra with the aim of building neural networks from scratch, we follow a simple pattern throughout: "
        "plain concepts first, intuitive analogies next, and then compact C code and visuals."
    ),
    # Slide 2
    (
        "Here is our six-part roadmap. We start with core building blocks, from nineteen-fifties perceptrons all the way to transformers, diffusion, and depth recurrence. "
        "Then we walk through how networks actually learn in C, explore hybrid architectures and fair experiments, examine the unverified Inkling 2 Mini claims, "
        "unpack consciousness and its epistemic limits, and finish with a hypothetical research pipeline and your next eight learning milestones. "
        "Keep one rule in mind as we go: always separate a model's architecture from its training objective and its decoding strategy."
    ),
    # Slide 3
    (
        "Let's start with the basic building blocks. In 1957, Frank Rosenblatt introduced the perceptron: you multiply inputs by weights, add a bias, and pass a threshold, "
        "just like a judge weighing evidence to reach a yes-or-no verdict. One perceptron alone can't solve nonlinear problems like XOR. "
        "To make learning smooth and differentiable, we use activations like sigmoid, which works like a dimmer switch instead of a binary light switch. "
        "Stacking layers of these neurons creates a multilayer perceptron, or MLP — think of company departments processing information in stages. "
        "And as a quick historical nod, Dennis Ritchie created C, Bjarne Stroustrup created C plus plus, and an earlier thread touched on Plato, though the exact philosophical note wasn't kept."
    ),
    # Slide 4
    (
        "Next, how simple local rules create global intelligence. In cellular automata like Conway's Game of Life, every cell looks at its eight neighbors and updates at the same time — "
        "which is why in C you use double buffering before swapping grids. It's like an ant colony: simple local rules produce complex global behavior. "
        "Neural cellular automata replace those fixed rules with a learned network, since a single perceptron can't capture all of Life's rules. "
        "Convolutional neural networks take that local-neighborhood idea to images, sliding shared filters like a detective scanning a photo with a magnifying glass. "
        "In 2012, AlexNet combined CNNs, GPUs, and ReLU to slash ImageNet top-five error from 26.2 percent down to 15.3 percent — the Wright brothers moment for modern deep learning."
    ),
    # Slide 5
    (
        "Now let's compare four sequence and refinement paradigms. An RNN carries a running hidden state step by step, like keeping a mental summary while reading a book, "
        "though compressing everything into one vector limits long-range recall. "
        "Transformers, introduced in 2017, use attention to let tokens consult each other directly — like a researcher flipping through an open textbook — while GPT-style causal masking generates one token at a time. "
        "Diffusion models work differently: they learn to reverse noise, and masked discrete diffusion can reconstruct many tokens in parallel, like a sculptor revealing a statue rather than a writer typing left to right — though parallel steps don't automatically guarantee faster speed. "
        "Finally, recurrent transformers either loop a block across depth or carry state across time, like a mathematician refining a solution — and again, extra passes don't automatically mean better results."
    ),
    # Slide 6
    (
        "How does a network actually learn? Four steps in a loop. First, forward propagation makes a prediction — taking the test. "
        "Second, the loss function measures the error — grading the test. Third, backpropagation uses the chain rule backward through the computation graph to trace which weights caused the mistake. "
        "Fourth, gradient descent nudges each weight opposite the gradient to improve next time. "
        "Look at the C loop on the left: starting from weight 0.5 with input 2 and target 4, after 100 steps the weight converges toward 2 and the prediction toward 4. "
        "Just note the scope: this is a single linear neuron without bias, not a full multilayer backprop implementation."
    ),
    # Slide 7
    (
        "Once you understand the base paradigms, you can combine them. RNN-Transformer hybrids like RWKV, Griffin, and RecurrentGemma blend attention with recurrent memory — "
        "and Jamba mixes attention with Mamba state-space layers, which aren't classical RNNs. "
        "You can also adapt pretrained models: to convert one to diffusion, you reuse the weights, adjust attention masking, train a masked denoising objective, and decode iteratively — DiffuLLaMA was mentioned here, though its exact method should be verified before citing. "
        "Converting to recurrence means reusing core blocks with a state interface and actually training for repeated passes; simply slapping on a loop isn't enough. "
        "Combining both — an outer diffusion loop over tokens with an inner depth-recurrent core — is an intriguing speculative proposal, not a proven win."
    ),
    # Slide 8
    (
        "To test these ideas rigorously, we need a fair, small-scale benchmark. Good starting checkpoints include SmolLM2-135M, Qwen3-0.6B, TinyLlama-1.1B, and Llama-3.2-1B. "
        "Under matched compute, you compare four arms: the unmodified baseline, a recurrent adaptation, a diffusion adaptation, and optionally the combined architecture. "
        "Don't just track accuracy — measure latency, memory usage, training cost, and robustness. Start small, and always verify model licenses and hardware requirements before scaling up."
    ),
    # Slide 9
    (
        "Now for our case study on Inkling 2 Mini — and let's flag this clearly up front: all of these claims come from earlier assistant responses and have not been independently verified, so treat them as unconfirmed until you check the primary sources. "
        "As reported, Thinking Machines Lab released a 26-billion-parameter model with a 1-million-token context window. "
        "Look at the diagram: 6 prelude layers feed into a 12-layer core that loops 3 times, followed by 6 final layers — turning 24 physical layers into 48 effective layer visits, with 8 of 128 experts selected per token per visit. "
        "Other unverified claims include sigmoid routing, short convolutions, over 1.5x training compute efficiency versus a non-looped baseline, and a variable-loop checkpoint whose task horizon jumped from 16 to 37 seconds at three passes. "
        "Check the three listed URLs directly before relying on any of these numbers."
    ),
    # Slide 10
    (
        "Even before verifying every spec, Inkling 2 Mini ties together our earlier foundations: MLP experts do the core compute, attention integrates context, convolutions handle local patterns, and depth recurrence reuses weights — "
        "sharing the iterative spirit of cellular automata while remaining a very different architecture. "
        "Looking ahead, we listed eight proposed research extensions — not proven omissions of the paper, just fertile directions: "
        "learned adaptive stopping, understanding diminishing returns across passes, adding persistent temporal memory across interactions, parallel diffusion decoding, "
        "continual learning without catastrophic forgetting, mechanistic interpretability of each loop, error verification, and metacognitive self-monitoring — without confusing that with consciousness."
    ),
    # Slide 11
    (
        "That brings us to consciousness and qualia. Problem-solving intelligence does not imply subjective experience. "
        "Qualia are the felt qualities of experience, like redness or pain — a temperature sensor measures cold, whereas a human actually feels cold. "
        "David Chalmers calls this the Hard Problem: why should physical information processing give rise to inner experience at all? "
        "Three major theories offer different lenses: Integrated Information Theory compares consciousness to a unified orchestra; Global Workspace Theory compares it to departments sharing a central bulletin board; "
        "and Recurrent Processing Theory highlights feedback loops. "
        "Crucially, there is no reliable evidence that current AI experiences qualia — and verbal claims, memory, recurrence, or self-monitoring are never sufficient proof."
    ),
    # Slide 12
    (
        "Here is the hypothetical ten-stage research pipeline we sketched — clearly labeled as unvalidated speculation, and definitely not a recipe for consciousness. "
        "Information flows from multimodal input through optional local convolutions, transformer attention, and MLP or mixture-of-experts blocks, "
        "into a depth-recurrent reasoning core governed by a learned metacognitive stopping controller, paired with persistent temporal memory, optional experience learning, and an outer diffusion decoder. "
        "The smart research priority is disciplined ablations: test adaptive recurrence and progress monitoring first, and only layer in memory and diffusion once their individual effects are clear. "
        "Watch closely for compute overhead, unstable loops, miscalibrated stopping, forgetting, memory contamination, and mistaking simulated introspection for real experience."
    ),
    # Slide 13
    (
        "Finally, look how far you've come and what's next. You've already explored fourteen foundational topics — from perceptrons, cellular automata, and AlexNet to transformers, diffusion, introductory backprop, and consciousness. "
        "Your next eight milestones move from theory directly into C code: mastering the chain rule and multilayer backpropagation, running learning-rate experiments, "
        "understanding embeddings, query-key-value attention, and mixture of experts, then coding and training an MLP and a small recurrent network from scratch in C, "
        "and ultimately building a toy transformer to compare recurrent and diffusion variants head to head. Ready whenever you want to dive into milestone one!"
    ),
]

async def synth_one(idx: int, text: str):
    out_path = OUT_DIR / f"slide-{idx:02d}.mp3"
    if out_path.exists() and out_path.stat().st_size > 1024:
        print(f"Skipping existing {out_path.name} ({out_path.stat().st_size // 1024} KB)")
        return
    for attempt in range(1, 5):
        try:
            communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
            await communicate.save(str(out_path))
            print(f"Generated {out_path.name} ({out_path.stat().st_size // 1024} KB)", flush=True)
            return
        except Exception as e:
            print(f"Slide {idx} attempt {attempt} failed: {e}", flush=True)
            await asyncio.sleep(1.5 * attempt)
    raise RuntimeError(f"Failed to synthesize slide {idx}")

async def main():
    transcript_path = OUT_DIR / "transcripts.json"
    transcript_path.write_text(json.dumps(NARRATIONS, indent=2), encoding="utf-8")
    for i, t in enumerate(NARRATIONS, start=1):
        await synth_one(i, t)
        await asyncio.sleep(0.4)

if __name__ == "__main__":
    asyncio.run(main())
