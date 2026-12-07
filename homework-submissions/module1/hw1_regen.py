import base64, sys, time
from pathlib import Path
import certifi, requests
CODE = Path("/Users/tolushekoni/AI_gen_media/production-ai-agents-for-media-generation/01-consistent-media-generation-on-serverless-gpus/code")
sys.path.insert(0, str(CODE))
from common import load_dotenv, wait_ready
OUT = Path(__file__).parent / "candidates"; OUT.mkdir(exist_ok=True)
env = load_dotenv(CODE / ".env"); base = env["BASE_URL"].rstrip("/")
wait_ready(base, env["TOKEN"], deadline_s=300)
PROMPTS = {
 "a": "Children's picture book illustration, soft watercolor and pencil outlines. A cheerful curly-haired toddler girl in a simple yellow dress stands in a sunny garden, looking up at three large soap bubbles, her hands held together in front of her. A small fluffy red monster with round ears sits beside her, smiling. Clean simple composition, two characters only, warm colors, plain grass background, no text, no signature, no watermark",
 "b": "Children's picture book illustration, gouache and soft pencil. A smiling toddler girl with curly hair blowing soap bubbles in a sunny meadow, one fluffy yellow duckling standing beside her, large clear bubbles floating above. Simple centered composition, two characters only, gentle pastel colors, cream paper texture, no text, no signature, no watermark",
}
for key, p in PROMPTS.items():
    for seed in (11, 22, 33, 44):
        r = requests.post(f"{base}/v1/images/generations", headers={"Authorization": f"Bearer {env['TOKEN']}"}, timeout=300, verify=certifi.where(),
            json={"model": "Efficient-Large-Model/Sana_1600M_1024px_diffusers", "prompt": p, "size": "1024x1024", "seed": seed, "num_inference_steps": 20, "response_format": "b64_json"})
        r.raise_for_status()
        (OUT / f"{key}-seed{seed}.png").write_bytes(base64.b64decode(r.json()["data"][0]["b64_json"]))
        print(key, seed, flush=True)
