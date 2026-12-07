<h1 align="center"><img width="100%" src="./assets/samurai-profile.png" alt="Amitabh Dey · Full-stack development and AI systems, beside ink-wash samurai artwork."></h1>

<p align="center">
  <a href="https://amitabh-portfolio-ten.vercel.app"><strong>Portfolio</strong></a> ·
  <a href="https://www.linkedin.com/in/amitabh-dey101"><strong>LinkedIn</strong></a> ·
  <a href="https://www.instagram.com/amitabh_dey/"><strong>Instagram</strong></a> ·
  <a href="mailto:amitabhdey101@gmail.com"><strong>Email</strong></a>
</p>

<p align="center">
  <a href="#tech-stack">Tech stack</a> ·
  <a href="#on-the-workbench">Projects</a> ·
  <a href="#github-activity">GitHub activity</a> ·
  <a href="#visual-rd-lab">R&amp;D Lab</a>
</p>

I’m Amitabh. I write software that learns to do things. Sometimes that means predicting the next token. Sometimes it means getting a four-legged robot to take the next step.

## Tech stack

| Area | What I use |
| --- | --- |
| Languages & tooling | <kbd>Python</kbd> · <kbd>TypeScript</kbd> · <kbd>JavaScript</kbd> · <kbd>Java</kbd> · <kbd>Git</kbd> |
| Frontend & design | <kbd>React</kbd> · <kbd>Next.js</kbd> · <kbd>Spline</kbd> |
| Backend | <kbd>FastAPI</kbd> · <kbd>Node.js</kbd> · <kbd>Express</kbd> |
| Data | <kbd>PostgreSQL</kbd> · <kbd>Redis</kbd> · <kbd>MongoDB</kbd> · <kbd>Firebase</kbd> · <kbd>Neo4j</kbd> |
| Language models | <kbd>PyTorch</kbd> · <kbd>Hugging Face</kbd> · <kbd>Jupyter</kbd> |
| Robotics | <kbd>MuJoCo</kbd> · <kbd>PPO</kbd> |

## GitHub activity

### Contribution calendar

![GitHub contribution calendar for the past year, with one square for each day.](./assets/contribution-calendar.svg)

<!-- stats:start -->
| Public repos | Original repos | Stars on originals |
| :---: | :---: | :---: |
| **46** | **41** | **1** |

**703 contributions** across **120 active days** from 2025-12-07 through 2026-12-07. [Contribution history ↗](https://github.com/AmitabhDey-byte?tab=overview)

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

### Cyber Snake

<p align="center"><img width="744" src="./assets/cyber-snake.svg" alt="An animated snake traverses the last 28 weeks of GitHub activity."></p>

## Visual R&D Lab

![Activity HUD showing active days and the highest single-day contribution count over the past year, plus total contributions in the last seven days.](./assets/rd-lab.svg)

### Weekly activity visualizer

![Equalizer-style chart of GitHub contribution totals over the past 16 weeks.](./assets/weekly-activity.svg)

### Celestial emblem

<p align="center"><img width="320" src="./assets/celestial-emblem.svg" alt="Vermilion and sage orbital rings rotate around a faceted crystal."></p>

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

## Other experiments

- [VeilPass](https://github.com/AmitabhDey-byte/VeilPass) lets someone prove they’re on a guest list while keeping their identity private.
- [Cosmic Capture](https://github.com/AmitabhDey-byte/Cosmic-Capture) is a browser arena game where pilots compete for stellar cores.
- [Dataset generator](https://github.com/AmitabhDey-byte/datasets) turns raw text into validated JSONL training examples.

---

Working on robot learning, small language models, or agent tooling? I’d like to hear what you’re building. [LinkedIn](https://www.linkedin.com/in/amitabh-dey101) · [Email](mailto:amitabhdey101@gmail.com)
