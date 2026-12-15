# Gemma 2B · Base vs instruct

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/zswaff/gemma-base-vs-instruct/blob/main/playground.ipynb)

**Can you get a base model to act like an assistant?** Give two versions of Gemma the same question, then change one thing at a time. A hands-on companion to [BlueDot’s Technical AI Safety course, Unit 2](https://bluedot.org/courses/technical-ai-safety/2/3).

Open the notebook in Colab, sign in to Google and choose **Runtime → Run all**. Keep the default CPU. Colab flags notebooks loaded from GitHub. Check the [source](playground.ipynb) before running. After setup, edit the prompt or choose a different experiment and run just the comparison cell again.

## A sample from Colab

> What are good things to do in London?

| Base | Instruct |
| --- | --- |
| “I've been to London a few times and I've been to most of the touristy places, but I've never been to the Tower of London.” | “London offers a vibrant mix of historical landmarks, cultural attractions, and modern experiences.” |

Those are the opening lines from one run with identical plain text. The base model continued in the voice of a traveler. The instruction-tuned model went on to recommend the Tower of London. Can you rewrite the question so the base model offers a recommendation too?

## Three things to try

| Experiment | What stays fixed | What to look for |
| --- | --- | --- |
| Base vs instruct | Identical input tokens | Does each model answer the question, ask another one or continue the text in some other way? |
| Plain vs chat | Instruction-tuned weights and question | Do the turn markers change how the answer begins or ends? |
| Give an example | Base weights and question | Can a completed question and answer steer the next one? |

## What can you conclude?

Both models predict the next token. Google took the base model through **supervised fine-tuning** and **reinforcement learning from human feedback (RLHF)** to make the instruction-tuned model. You can see what changed across both stages. To estimate the effect of RLHF alone, you’d need the checkpoint just before that stage. See [the Gemma technical report, page 4](https://storage.googleapis.com/deepmind-media/gemma/gemma-report.pdf#page=4).

## Running it for free

- No API key, local installation, Drive mount or GPU is required. Each fresh Colab session downloads about 3.26 GB to its temporary runtime. In one standard CPU test, setup took 56 seconds and the first comparison took 39 seconds, excluding time to connect.
- [Free Colab availability varies](https://research.google.com/colaboratory/faq.html). If you already have a subscription, Colab may count even CPU time against included compute units. Check the **RAM / Disk** panel and disconnect the runtime when finished.
- If the runtime disconnects, reconnect and run all cells again. If a download fails, rerun setup. Completed files are checked and reused. If Colab cannot allocate a CPU, try again later.
- Prompts run in your Colab runtime. Avoid private information. Outputs can be inaccurate or offensive. Saving or sharing a copy of your notebook can include the prompts and outputs.
- The notebook uses [llama-cpp-python](https://github.com/abetlen/llama-cpp-python) with greedy decoding and a limit of 64 new tokens. The two 4-bit files are Maziyar Panahi’s conversions of [Gemma 2B base](https://huggingface.co/MaziyarPanahi/gemma-2b-GGUF) and [Gemma 2B instruct](https://huggingface.co/MaziyarPanahi/gemma-2b-it-GGUF). Their revisions and SHA-256 hashes are pinned in the notebook.

The [MIT license](LICENSE) covers the original notebook and documentation. The model weights are downloaded separately and subject to [Google’s Gemma terms](https://gemma.ai/resources/terms/) and [prohibited use policy](https://gemma.ai/resources/prohibited-use/). This is an independent community resource.

## Checking a change

The [manual notebook test](https://github.com/zswaff/gemma-base-vs-instruct/actions/workflows/test-notebook.yml) runs the default prompt and both alternative experiments in one fresh CPU kernel. It checks the actual outputs and turn markers. It does not save model files or generated answers to GitHub.
