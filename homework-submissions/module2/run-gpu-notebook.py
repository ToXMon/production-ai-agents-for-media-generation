"""Run the pinned notebook's Endpoint or Job section from its code directory."""
import ast
import asyncio
import inspect
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import nebius_serverless as ns
from pydantic_ai import ModelRetry


async def run_cell(notebook, path, i, namespace):
    cell = notebook["cells"][i]
    if cell["cell_type"] != "code":
        return
    print(f"{datetime.now(timezone.utc).isoformat()} starting {path.name} cell {i}")
    source = "".join(cell["source"])
    if namespace.get("hw1") and path.name == "03-gpu-tools.ipynb" and i == 14:
        source = source.replace("animated Christmas card", "children's picture book")
        source = source.replace("Answer with the path", "Call generate_image at most once. Answer with the path")
    code = compile(source, f"{path}:cell-{i}", "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
    value = eval(code, namespace)
    if inspect.isawaitable(value):
        await value


async def main():
    path = Path("03-gpu-tools.ipynb")
    notebook = json.loads(path.read_text())
    ns.configure(project=sys.argv[1])
    question = sys.argv[2] if len(sys.argv) > 2 else "Q1"
    if question not in {"Q1", "Q2", "HW1"}:
        raise SystemExit("Choose Q1, Q2, or HW1")
    namespace = dict(__name__="__main__", ns=ns, datetime=datetime, ModelRetry=ModelRetry)
    hw1 = question == "HW1"
    namespace["hw1"] = hw1
    indices = (3, 4, 6, 22, 24, 26, 28, 30) if question == "Q2" else range(17)
    for i in indices:
        await run_cell(notebook, path, i, namespace)
        if hw1 and i == 6:
            namespace["IDEA"] = Path("../../hw1-brief.md").read_text()
    images = namespace["options" if question == "Q2" else "images"]
    print("Image paths:", [str(path) for path, _ in images])
    print(f"{question} image count: {len(images)}")
    if hw1:
        assert len(images) == 1, "Expected one new Sana image"
        path = Path("04-judge-loop.ipynb")
        notebook = json.loads(path.read_text())
        namespace["brief"] = namespace["IDEA"]
        for i in (4, 8, 10, 12):
            await run_cell(notebook, path, i, namespace)
        model = namespace["MODEL_NAME"]
        reviewer = namespace["image_judge_for"](namespace["token_factory_model"](model))
        image, prompt = images[0]
        result = await namespace["judge"](reviewer, Path(image))
        review = {"image": image, "prompt": prompt, "judge_model": model, **result.output.model_dump()}
        Path("../../hw1-live-review.json").write_text(json.dumps(review, indent=2) + "\n")
        print("HW1 live review:", review)
    print(f"{question} notebook section completed")


if __name__ == "__main__":
    asyncio.run(main())
