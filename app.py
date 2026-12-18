import json
import os
import re
from pathlib import Path

from flask import Flask, abort, jsonify

app = Flask(__name__)
DEFAULT_SPEC_DIRECTORY = Path(__file__).resolve().parent / "specs"


@app.route("/<sdk_name>/podspec.json")
def podspec(sdk_name):
    if not re.fullmatch(r"[a-zA-Z0-9_-]+", sdk_name):
        abort(404)

    directory = Path(os.environ.get("PODSPEC_DIRECTORY", DEFAULT_SPEC_DIRECTORY))
    try:
        with (directory / f"{sdk_name}.json").open(encoding="utf-8") as file:
            spec = json.load(file)
    except FileNotFoundError:
        abort(404)
    except (OSError, ValueError):
        abort(500)

    if not isinstance(spec, dict):
        abort(500)
    return jsonify(spec)
