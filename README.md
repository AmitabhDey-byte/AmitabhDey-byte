<h1 align="center"><picture><source media="(prefers-reduced-motion: reduce)" srcset="./assets/samurai-profile.png"><img width="100%" src="./assets/samurai-profile.svg" alt="Amitabh Dey · Full-stack developer. Samurai artwork above a 12-week contribution skyline. Activity totals are also listed below."></picture></h1>

<p align="center"><a href="https://amitabh-portfolio-ten.vercel.app"><b>Portfolio ↗</b></a>　·　<a href="#github-activity">Activity</a>　·　<a href="#on-the-workbench">Projects</a>　·　<a href="#under-the-hood">Stack</a>　·　<a href="mailto:amitabhdey101@gmail.com">Email</a></p>

I’m Amitabh. I write software that learns to do things. Sometimes that means predicting the next token. Sometimes it means getting a four-legged robot to take the next step.

## GitHub activity

<!-- stats:start -->
| Public repos | Original repos | Stars on originals |
| :---: | :---: | :---: |
| **46** | **41** | **1** |

**70 contributions** across **14 active days** from 2026-09-15 through 2026-12-07. [Contribution history ↗](https://github.com/AmitabhDey-byte?tab=overview)

<details>
<summary><b>Primary languages by original repository</b></summary>

| Language | Repositories |
| --- | ---: |
| Python | 10 |
| Jupyter Notebook | 9 |
| TypeScript | 9 |
| JavaScript | 6 |
| HTML | 3 |
| Rust | 1 |

</details>
<!-- stats:end -->

## On the workbench

### [Midori ↗](https://github.com/AmitabhDey-byte/Midori)

**How do you teach twelve servos to walk?** Midori is my four-legged spider robot. In MuJoCo I can steer it, record a crawl, and replay a learned policy to see where its feet actually land.

<details>
<summary><b>Inside a training run</b></summary>

The gait controller gives me a repeatable baseline. I record joint motion from the simulator, train a locomotion policy, then test forward, backward, and turning commands separately. Goal navigation has its own PPO training loop.

[Explore the simulator](https://github.com/AmitabhDey-byte/Midori/tree/master/mujoco) · [See the training runs](https://github.com/AmitabhDey-byte/Midori/tree/master/training)

</details>

### [BIJA-150M ↗](https://github.com/AmitabhDey-byte/BIJA-150M-BASE)

**149M parameters. 5.84B training tokens.** I built a decoder-only language model from scratch, including the tokenizer, training loop, and code for loading the model in Hugging Face.

<details>
<summary><b>Open the model notebook</b></summary>

A byte-level tokenizer feeds 512-token sequences into an 18-layer transformer. The notebook follows the data from preprocessing through training and export.

[Read the training notebook](https://github.com/AmitabhDey-byte/BIJA-150M-BASE/blob/main/BIJA_150M.ipynb)

</details>

### [Agent Bazaar ↗](https://github.com/AmitabhDey-byte/Agent_Bazaar)

**What does an agent actually cost?** Start with a goal and a budget. Specialist agents bid on the work, and you can trace each accepted bid through delivery and payment on Base Sepolia.

## Under the hood

| Where I work | What I reach for |
| --- | --- |
| Robotics | <kbd>Python</kbd> · <kbd>MuJoCo</kbd> · <kbd>PPO</kbd> |
| Language models | <kbd>PyTorch</kbd> · <kbd>Jupyter</kbd> · <kbd>Hugging Face</kbd> |
| Web & APIs | <kbd>TypeScript</kbd> · <kbd>Next.js</kbd> · <kbd>FastAPI</kbd> · <kbd>Node.js</kbd> |
| Data | <kbd>PostgreSQL</kbd> · <kbd>Redis</kbd> · <kbd>MongoDB</kbd> |

## Other experiments

- [VeilPass](https://github.com/AmitabhDey-byte/VeilPass) lets someone prove they’re on a guest list while keeping their identity private.
- [Cosmic Capture](https://github.com/AmitabhDey-byte/Cosmic-Capture) is a browser arena game where pilots compete for stellar cores.
- [Dataset generator](https://github.com/AmitabhDey-byte/datasets) turns raw text into validated JSONL training examples.

---

Working on robot learning, small language models, or agent tooling? I’d like to hear what you’re building. [LinkedIn](https://www.linkedin.com/in/amitabh-dey101) · [Email](mailto:amitabhdey101@gmail.com)
