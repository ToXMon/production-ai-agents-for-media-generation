# Module 2 homework: Media Agent

My submission for [DataTalksClub’s six-question Module 2 homework](https://datatalks.club/courses/production-ai-agents-generative-media/02-multi-agent-media-workflows/homework/intro). I started from the course’s [pinned notebooks](https://github.com/DataTalksClub/production-ai-agents-for-media-generation/tree/2f2c3b3726daef0df1cde12fb3c9c48f72163183/02-multi-agent-media-workflows).

## Results

| Question | Result | Evidence |
|---|---|---|
| Q1: Endpoint tool calls | **3** — start, generate, stop | [Run excerpt](evidence/q1.txt) · [bicycle image](images/q1-bicycle.png) |
| Q2: Images from a Job | **4** — six prompts rejected before a Job existed; four prompts accepted by one Job | [Run excerpt](evidence/q2-q3.txt) · [four-image contact sheet](images/q2-options.png) |
| Q3: Cost per image | **$0.03** — `216.81 / 3600 × $2.07 / 4 = $0.031166` using the homework formula | [Timing and count](evidence/q2-q3.txt) |
| Q4: Shorter brief | **2 PASS** — the signature was no longer forbidden | [Three verdicts](evidence/q4-verdicts.json) |
| Q5: Judge consistency | **15/15 matches** — five reviews of each of the three fixtures | [All 15 verdicts](evidence/q5-verdicts.json) |
| Q6: One-batch replay | **2 reviews**, both `RETRY`; the second batch was refused and `card.clips` was `None` | [Trace](evidence/q6.txt) · [Final card state](evidence/q6-result.json) |

### Notebooks with runs

- [03 — Endpoint and Job](02-multi-agent-media-workflows/code/03-gpu-tools.ipynb): Q1–Q3. I kept Sana, H100 spot, 832×480, and the image seed. The pinned Endpoint container returned HTTP 500 during Sana’s image decode, so I changed the serving tag to Nebius’s [updated `660347b` template](https://github.com/nebius/serverless-ai-cookbook/tree/660347b/templates/endpoint-sana). The next run generated the image and stopped the Endpoint. The original Job worker was unchanged.
- [04 — Shorter brief](02-multi-agent-media-workflows/code/04-judge-loop-q4.ipynb): Q4.
- [04 — Full brief and one-batch replay](02-multi-agent-media-workflows/code/04-judge-loop.ipynb): Q5–Q6. The replay used prepared images and never started a video GPU. The judge was `zai-org/GLM-5.3-Flash`.

The notebook output cells contain selected, sanitized output from the recorded command-line runs. The complete judge verdicts are linked in the table. I independently checked that the Endpoint was stopped and the batch Job was completed.

## Learning in Public: one duckling, not two

I returned to my [Homework 1 picture-book idea](https://github.com/ToXMon/production-ai-agents-for-media-generation/tree/homework-module1/homework-submissions/module1): a curly-haired toddler, bubbles, and **exactly one yellow duckling**. The agent started Sana, generated a fresh image, and shut the Endpoint down. Then a separate judge checked the image against [my brief](hw1-brief.md).

| [Original HW1 illustration](images/hw1-original.png) — PASS | [New agent illustration](images/hw1-agent-two-ducklings.png) — RETRY |
|---|---|
| ![Original illustration with one duckling](images/hw1-original.png) | ![New illustration with two ducks](images/hw1-agent-two-ducklings.png) |

The new prompt explicitly asked for one duckling, but the model drew two. The judge caught the extra duck; it did not edit the image or run a regeneration. See the [tool-call excerpt](evidence/hw1-extension.txt), [new review](evidence/hw1-live-review.json), and [reviews of the older images](evidence/hw1-reference-reviews.json).

## Run locally

From the `02-multi-agent-media-workflows/code` directory here, use Python 3.12 and install `pydantic-ai==2.81.0`, `nebius-serverless==0.2.1`, `python-dotenv`, `requests`, `pillow`, and `notebook`. Set `NEBIUS_API_KEY` in a local, untracked `.env`. Q1 and the storybook extension also need an authenticated Nebius CLI and a compatible project. Q2 additionally needs `BUCKET`, a private bucket in that project, and AWS CLI credentials for downloads. Nothing here includes credentials.

Open the notebooks to run individual sections. For the recorded GPU paths, run `python ../../run-gpu-notebook.py YOUR_PROJECT_ID Q1` from `code/` (use `Q2` for the Job or `HW1` for the storybook extension). These paths start billable GPU resources; the judge-only replay does not.
