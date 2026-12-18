# SDK Podspec Server

A Flask service for serving CocoaPods specification JSON files for SDKs. Each SDK has a JSON file in a configurable directory.

## Run locally

Use Python 3.9 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
flask --app app run
```

Request the included example.

```bash
curl http://127.0.0.1:5000/example-sdk/podspec.json
```

## Add an SDK

Place a JSON specification in `specs/` named `<sdk-name>.json`. For example, `specs/my-sdk.json` is available at `/my-sdk/podspec.json`. Names may contain letters, numbers, underscores, and hyphens.

Use the fields supported by CocoaPods for your SDK. The included example contains placeholder metadata and URLs that you should replace with your own.

To serve files from another directory, set `PODSPEC_DIRECTORY` before starting the application.

```bash
PODSPEC_DIRECTORY=/path/to/specs flask --app app run
```

The server reads the file on each request. Unknown names return HTTP 404. Unreadable files or invalid JSON return HTTP 500.

## Files

- `app.py` contains the Flask route.
- `specs/example-sdk.json` contains a sample specification.
- `requirements.txt` lists the Python dependency.
