# Cloud DemandBase

A hands-on Python learning repository exploring cloud integrations and AI-powered application workflows. The current code focuses on **AWS S3 automation with Boto3** and small **Google Gemini API experiments**, including conversational prompts, terminal chat, a Streamlit interface, and image-based prompting.

> **Project status:** Learning / experimental. The AWS S3 examples are implemented as standalone scripts. The Gemini examples are prototypes under `test/`. The packaged CLI entry point is currently a placeholder.

## What’s in the repository?

### AWS S3 with Boto3

The `Boto3/` directory contains scripts for interacting with Amazon S3:

- **List buckets** — create an S3 client and print the buckets available to the configured AWS identity.
- **Upload objects** — upload a local file to an S3 bucket under a chosen object key.
- **List objects** — list objects in a bucket, optionally filtered by a prefix.
- **Download objects** — download an S3 object to a local destination.

Relevant files:

| File | Purpose |
| --- | --- |
| `Boto3/main.py` | Lists S3 buckets and handles common Boto3 errors. |
| `Boto3/upload.py` | Demonstrates upload, prefix-based listing, and download operations. |

### Gemini API experiments

The `test/` directory contains small examples using the Google Gen AI SDK:

| File | Experiment |
| --- | --- |
| `test/apiCall.py` | Sends a single prompt to a Gemini model. |
| `test/hist.py` | Demonstrates a multi-turn chat session with conversation context. |
| `test/interactiveLoop.py` | Runs a terminal chat loop until the user enters `exit`. |
| `test/streamApp.py` | Minimal Streamlit interface for submitting a prompt and displaying a response. |
| `test/uploadImg.py` | Sends an image and a text question to a Gemini model. |
| `test/SuperMarioPipe.png` | Sample image used by the image-prompting experiment. |

The Gemini and Streamlit examples are exploratory scripts, not yet part of the installable package.

## Tech stack

- **Python** (`>=3.9`, as declared in `pyproject.toml`)
- **Boto3 / Botocore** for AWS SDK access
- **Google Gen AI SDK** for Gemini experiments
- **Streamlit** for a minimal prompt UI
- **Pillow** for opening the sample image
- **uv** for project and dependency management (lockfile included)

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/himanshunexus/Cloud-DemandBase.git
cd Cloud-DemandBase
```

### 2. Set up the Python environment

This project uses `pyproject.toml` and includes a `uv.lock` file.

```bash
uv sync
```

The declared runtime dependency is Boto3. The development dependency group includes S3 type stubs.

### 3. Configure AWS credentials

The S3 scripts use the standard Boto3 credential provider chain. Configure credentials using an AWS profile, environment variables, or an IAM role.

For local development, an AWS profile can be configured with:

```bash
aws configure
```

Make sure the selected identity has the required S3 permissions. For the examples in this repository, that generally includes permissions such as `s3:ListAllMyBuckets`, `s3:ListBucket`, `s3:PutObject`, and `s3:GetObject`, scoped to the resources you intend to use.

**Security:** Never commit AWS access keys, service-account credentials, API keys, or other secrets. Use IAM roles or environment-based secret management where possible.

### 4. Run the S3 examples

List buckets:

```bash
uv run python Boto3/main.py
```

Run the upload/list/download demonstration:

```bash
uv run python Boto3/upload.py
```

The upload example currently uses the bucket name `s3-demo-firstone`. Change `BUCKET_NAME` in `Boto3/upload.py` to a bucket you own and have permission to access before running it. The script creates a local `hello.txt`, uploads it to `uploads/hello.txt`, lists that prefix, and downloads the object.

## Running the Gemini experiments

The Gemini samples expect the Google Gen AI SDK and, for the UI and image examples, their respective optional libraries. Install them in your environment:

```bash
uv add google-genai streamlit pillow
```

Set your API key as an environment variable instead of hard-coding it in a script:

```bash
export GEMINI_API_KEY="your-api-key"
```

Then update the sample scripts to initialize the client from the environment, for example:

```python
import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
```

Run an experiment:

```bash
uv run python test/apiCall.py
uv run python test/interactiveLoop.py
uv run streamlit run test/streamApp.py
uv run python test/uploadImg.py
```

For the image example, run it from the repository root so the relative path `SuperMarioPipe.png` can be resolved, or adjust the image path in the script.

The model identifier shown in the sample files is illustrative and may need to be changed to a model currently available to your Google AI project.

## Repository layout

```text
.
├── Boto3/
│   ├── main.py          # List S3 buckets
│   ├── upload.py        # Upload, list, and download S3 objects
│   ├── hello.txt
│   └── p.py
├── src/
│   ├── cloud_demandbase/ # Installable package (starter entry point)
│   └── llm_cli/          # Reserved CLI package; currently a placeholder
├── test/
│   ├── apiCall.py
│   ├── hist.py
│   ├── interactiveLoop.py
│   ├── streamApp.py
│   ├── uploadImg.py
│   └── SuperMarioPipe.png
├── pyproject.toml
├── uv.lock
└── README.md
```

## Current limitations

- The `cloud-demandbase` console command currently prints a starter greeting; it does not yet expose the S3 or Gemini examples.
- The `src/llm_cli/cli.py` module is empty, so a standalone LLM CLI is not implemented yet.
- The Gemini and Streamlit scripts are experiments and are not included in the project's declared dependencies by default.
- The S3 upload script uses a demo bucket name that must be configured for your own AWS account.
- The sample Gemini scripts currently contain placeholder API-key initialization; use an environment variable as shown above before running them.

## Roadmap

- [ ] Move S3 operations into reusable package modules.
- [ ] Make the S3 bucket name and object paths configurable through CLI arguments or environment variables.
- [ ] Add automated tests with mocked AWS responses.
- [ ] Build the planned LLM command-line interface.
- [ ] Standardize Gemini configuration and error handling.
- [ ] Add usage examples and CI checks as the project grows.

## Contributing

Contributions and suggestions are welcome. For a change:

1. Fork the repository.
2. Create a focused feature or documentation branch.
3. Make and test your changes.
4. Open a pull request describing the motivation and validation performed.

## Author

**Himanshu Goswami**

- GitHub: [@himanshunexus](https://github.com/himanshunexus)

---

This repository is a practical workspace for learning cloud automation and integrating AI APIs with Python.