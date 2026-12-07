# Homework 1: Sana storybook illustration on a Nebius Endpoint

A children's storybook scene: a curly-haired toddler girl and a small fluffy red monster chase giant soap bubbles through a sunny garden, with a puppy and a duckling.

![Generated image](bubbles-garden.png)

Prompt, seed 7, 1024x1024, 20 steps:

> A children's storybook illustration of a curly-haired toddler girl and a small fluffy red monster laughing as they chase giant shimmering soap bubbles in a sunny garden, with a fluffy puppy and a yellow duckling, soft watercolor, warm colors, no text

## Setup

- Model: Sana 1.6B (`Efficient-Large-Model/Sana_1600M_1024px_diffusers`)
- Run: Nebius Serverless Endpoint from the cookbook Sana template, called from my laptop
- GPU: L40S, preemptible, eu-north1 (`gpu-l40s-a`, `1gpu-8vcpu-32gb`)
- Generated 10 times with the same prompt, seed and settings. All 10 PNGs came out byte-identical (`asset-000` and `asset-009` have the same MD5).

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

- `hw1_run.py`: the script that waited for the endpoint, generated 10 images and timed each call
- `metrics.json`: the raw timings
