# Homework 1: Sana storybook illustration on a Nebius Endpoint

A children's storybook scene: a curly-haired toddler girl blowing soap bubbles in a sunny meadow, with a yellow duckling beside her.

![Final image](bubbles-duckling.png)

Final image prompt (seed 11, 1024x1024, 20 steps):

> Children's picture book illustration, gouache and soft pencil. A smiling toddler girl with curly hair blowing soap bubbles in a sunny meadow, one fluffy yellow duckling standing beside her, large clear bubbles floating above. Simple centered composition, two characters only, gentle pastel colors, cream paper texture, no text, no signature, no watermark

## How I got this image

My first prompt (a girl, a fluffy red monster, a puppy and a duckling, seed 7) came out with deformed animals, a mangled hand and a fake signature in the corner: see `timing-run-seed7.png`. I ran all 10 timing runs on that prompt. Because the seed was fixed, all 10 images were byte-identical.

I then restarted the endpoint and generated 8 more images (2 simpler prompts x 4 seeds, `hw1_regen.py`). The changes: two characters instead of four, concrete media (gouache and pencil), hands kept simple, and "no signature, no watermark" in the prompt. I picked the best one by eye. A second candidate had a faint signature, so I dropped it.

**The timings below come from the first prompt (seed 7). The final image comes from the second run and was not timed.**

## Setup

- Model: Sana 1.6B (`Efficient-Large-Model/Sana_1600M_1024px_diffusers`)
- Run: Nebius Serverless Endpoint from the cookbook Sana template, called from my laptop
- GPU: L40S, preemptible, eu-north1 (`gpu-l40s-a`, `1gpu-8vcpu-32gb`)
- Timing run: 10 generations with the same prompt, seed 7 and settings. All 10 PNGs were byte-identical.

## Measurements

| What | Value |
|---|---|
| `t_start` (create to RUNNING) | 137.3 s (created 22:25:09.7Z, RUNNING seen 22:27:27Z, polled every 3 s) |
| `t_ready` (model load) | 49.1 s, taken from the server log line `ready in 49.1s`. My client-side poll started too late to measure it. |
| `t_gen` per asset, median of 10 | 3.72 s |
| `t_gen` per asset, all runs | 6.06, 3.60, 2.94, 3.90, 3.84, 3.15, 2.90, 3.20, 37.42, 30.76 s |

Runs 9 and 10 took 37 s and 31 s. I don't know why. The median ignores them.

## Cost

Rate: $0.7412 per hour. I added up the preemptible L40S AMD rows on the [Nebius pricing page](https://docs.nebius.com/compute/resources/pricing): GPU $0.65, 8 CPUs at $0.005 each, 32 GiB RAM at $0.0016 each. Preemptible prices change, and the page doesn't say whether `gpu-l40s-a` is the AMD or the Intel variant. I assumed AMD.

- `c` = rate x `t_gen` = $0.000766 per image
- `F` = rate x (`t_start` + `t_ready`) = $0.0384 per run
- Cost per asset at N = 1000: `F/1000 + c` = **$0.000804**

For comparison, fal.ai sells Sana at [$0.001 per megapixel](https://fal.ai/models/fal-ai/sana), about $0.00105 for a 1024x1024 image (my arithmetic, the page quotes no per-image price). That puts breakeven at roughly 136 images per run.

## Files

- `hw1_run.py`: waited for the endpoint, generated 10 images and timed each call
- `hw1_regen.py`: generated the 8 candidate images for the final pick
- `metrics.json`: the raw timings
