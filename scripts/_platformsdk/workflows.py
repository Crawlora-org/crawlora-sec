"""Add workflow helpers to the focused web and datasets clients."""

import json
from pprint import pformat
from pathlib import Path
import shutil


def dataset_metadata(spec: dict) -> dict:
    def resolve(schema):
        if "$ref" in schema:
            return spec["definitions"][schema["$ref"].rsplit("/", 1)[1]]
        return schema

    metadata = {}
    for path, methods in spec["paths"].items():
        if not path.startswith("/datasets/") or not path.endswith("/search"):
            continue
        operation = methods["get"]
        query = {p["name"]: p for p in operation["parameters"] if p["in"] == "query"}
        envelope = resolve(operation["responses"]["200"]["schema"])["properties"]
        data = resolve(envelope["data"])["properties"]
        rows = [key for key, schema in data.items() if schema.get("type") == "array"]
        if len(rows) != 1 or "page_size" not in query or not ({"page", "cursor"} & query.keys()):
            continue
        paging = [query[name] for name in ("page", "page_size") if name in query]
        has_window = any("10000" in param.get("description", "").replace(",", "") for param in paging)
        metadata[operation["operationId"]] = {
            "rows": rows[0], "cursor": "cursor" in query,
            "query": sorted(query),
            "window": 10000 if has_window else None,
        }
    return metadata


def emit(root: Path, config: dict, spec: dict, assets: Path) -> None:
    platform = config["platform"]
    if platform not in {"web", "datasets"}:
        return
    source = Path(__file__).parent / "templates" / "workflows" / platform
    package = root / "python" / config["module_name"]
    javascript = root / "javascript" / "src"
    py_template = (source / "workflows.py").read_text()
    js_template = (source / "workflows.js").read_text()
    types = (source / "workflows.d.ts").read_text()
    if platform == "datasets":
        metadata = dataset_metadata(spec)
        py_template = py_template.replace("__DATASET_METADATA__", pformat(metadata, width=100))
        js_template = js_template.replace("__DATASET_METADATA__", json.dumps(metadata, indent=2))
        types = types.replace("__DATASET_OPERATIONS__", " | ".join(map(json.dumps, metadata)) or "never")
    (package / "workflows.py").write_text(py_template)
    (javascript / "workflows.js").write_text(js_template)
    (javascript / "workflows.d.ts").write_text(types)
    names = (source / "exports.txt").read_text().split()
    for suffix in (".py", ".pyi"):
        init = package / ("__init__" + suffix)
        imports = ", ".join(f"{name} as {name}" for name in names)
        init.write_text(init.read_text() + f"\nfrom .workflows import {imports}\n__all__ += {names!r}\n")
    for filename in ("index.js", "index.d.ts"):
        index = javascript / filename
        index.write_text(index.read_text() + '\nexport * from "./workflows.js";\n')
    for lang, filename in (("python", "test_workflows.py"), ("javascript", "workflows.test.js"), ("javascript", "workflows.test.ts")):
        test_dir = root / lang / ("tests" if lang == "python" else "test")
        content = (source / filename).read_text().replace("__MODULE__", config["module_name"])
        (test_dir / filename).write_text(content)
    shutil.copyfile(source / "WORKFLOWS.md", root / "WORKFLOWS.md")
    for readme in [root / "README.md", root / "python/README.md", root / "javascript/README.md"]:
        url = config["repository"].rstrip("/") + "/blob/main/WORKFLOWS.md"
        if readme.parent == root:
            url = "./WORKFLOWS.md"
        readme.write_text(readme.read_text() + f"\n## Workflow helpers\n\n[Python and JavaScript examples]({url})\n")
