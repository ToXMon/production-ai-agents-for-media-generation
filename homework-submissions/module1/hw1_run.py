"""HW1: wait for Sana endpoint, generate N images with fixed prompt/seed, time each, write metrics.json."""
import base64, json, statistics, sys, time
from datetime import datetime, timezone
from pathlib import Path

import certifi, requests

CODE = Path("/Users/tolushekoni/AI_gen_media/production-ai-agents-for-media-generation/01-consistent-media-generation-on-serverless-gpus/code")
sys.path.insert(0, str(CODE))
from common import load_dotenv, wait_ready

OUT = Path(__file__).parent
RUNNING_AT = datetime(2026, 12, 7, 22, 27, 27, tzinfo=timezone.utc)
CREATED_AT = datetime(2026, 12, 7, 22, 25, 9, 695142, tzinfo=timezone.utc)
N, SEED, SIZE = 10, 7, "1024x1024"
PROMPT = ("A children's storybook illustration of a curly-haired toddler girl and a small fluffy red "
          "monster laughing as they chase giant shimmering soap bubbles in a sunny garden, with a "
          "fluffy puppy and a yellow duckling, soft watercolor, warm colors, no text")

env = load_dotenv(CODE / ".env")
base = env["BASE_URL"].rstrip("/").removesuffix("/v1")
hdr = {"Authorization": f"Bearer {env['TOKEN']}"}

wait_ready(base, env["TOKEN"], deadline_s=120)
ready_at = datetime.now(timezone.utc)
ready_wait_s = 49.1  # server log "ready in 49.1s"; client-side poll started too late to measure

lat = []
for i in range(N):
    t = time.perf_counter()
    r = requests.post(f"{base}/v1/images/generations", headers=hdr, timeout=300, verify=certifi.where(),
        json={"model": "Efficient-Large-Model/Sana_1600M_1024px_diffusers", "prompt": PROMPT, "size": SIZE,
              "seed": SEED, "num_inference_steps": 20, "response_format": "b64_json"})
    r.raise_for_status()
    lat.append(time.perf_counter() - t)
    (OUT / f"asset-{i:03d}.png").write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
    print(f"asset {i}: {lat[-1]:.3f}s", flush=True)

m = {"created_at": CREATED_AT.isoformat(), "running_at": RUNNING_AT.isoformat(), "ready_at": ready_at.isoformat(),
     "startup_s": (RUNNING_AT - CREATED_AT).total_seconds(), "ready_wait_s": ready_wait_s,
     "latency_s": lat, "median_latency_s": statistics.median(lat), "size": SIZE, "seed": SEED, "prompt": PROMPT}
(OUT / "metrics.json").write_text(json.dumps(m, indent=2))
print("done; median =", statistics.median(lat))
