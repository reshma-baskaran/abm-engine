# Quickstart

ABM Engine is a local, evidence-first research tool. It helps you select
buying-signal hypotheses, render research queries, record sourced observations,
and prepare a reviewable message brief. It does not enrich contacts, send
campaigns, or connect to a vendor account.

## Try the synthetic example first

From the repository root, run these commands with Python 3.9 or later.
This offline exercise uses fictional, pre-reviewed evidence and a reserved domain.
A real run requires you to verify the source, date, and reviewer.

```bash
demo_dir=$(mktemp -d)
PYTHONPATH=src python3 -m abm_engine.cli account-run \
  --brief examples/campaign-brief.json --company-name "Example Operator" \
  --company-domain example.com --industry "Services" --out "$demo_dir/account"
cp examples/evidence-record.json "$demo_dir/account/evidence.json"
PYTHONPATH=src python3 -m abm_engine.cli evidence-validate "$demo_dir/account/evidence.json"
PYTHONPATH=src python3 -m abm_engine.cli brief-build \
  --brief "$demo_dir/account/campaign-brief.json" --evidence "$demo_dir/account/evidence.json" \
  --out "$demo_dir/account/message-brief.md"
```

Expect `needs_research` after intake and a message brief for human review at
the end. Workspaces are single-initialization. To resume, edit the existing
evidence and rebuild the brief. Create a separate path for a different
campaign. Leave the default portable pack selected when changing sectors.
The optional legacy pack contains sector- and offer-specific hypotheses and
mixed historical weights. Its output is unsuitable for comparing accounts
across sectors.

## 1. Clone and install

To contribute your own changes, choose **Fork** on GitHub and clone your fork.
The upstream clone below is enough to run the examples as-is. Keep populated
workspaces outside either checkout.

```bash
git clone https://github.com/reshma-baskaran/abm-engine.git
cd abm-engine
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

If your environment cannot install Python build dependencies, run the CLI
directly from the checkout instead:

```bash
PYTHONPATH=src python -m abm_engine.cli stats
```

## 2. Create a local workspace

Copy the configuration example and change `workspace_path` to a location
outside this public repository:

```bash
cp abm-engine.config.example.json abm-engine.config.json
python3 scripts/init_workspace.py --config abm-engine.config.json
```

The local configuration file is ignored by Git. The initializer creates a
blank research workspace and does not overwrite existing files unless
`--overwrite` is explicitly supplied.

## 3. Inspect the library

```bash
abm-engine stats
abm-engine search "product launch" --limit 5
abm-engine render public_product_launch \
  --company-name "YOUR_COMPANY_NAME"
```

The CLI defaults to the 21-signal industry-agnostic pack. Inspect the original
866 retail and financial-services definitions with `abm-engine --pack legacy stats`.
Do not apply their sector weights to another industry.

Treat every returned signal as a research hypothesis. A signal definition is
not evidence of buying intent.

## 4. Run an account intake

Complete `templates/campaign-brief.json`, then run:

```bash
abm-engine account-run \
  --brief templates/campaign-brief.json \
  --company-name "YOUR_COMPANY_NAME" \
  --company-domain example.com \
  --industry "YOUR INDUSTRY" \
  --out /path/outside/the/repository/account-name
```

If seller, offer, buyer, proof, objective, desired action, operating problem,
or consequence is missing, the command exits with `needs_input` and creates no
message brief. With complete inputs it advances only to `needs_research`.

## 5. Record and validate evidence

Use the blank files copied into the workspace's `templates/` directory:

- `research-record.md` for the account research map
- `evidence-record.json` for source-backed observations
- `message-brief.md` for approved message inputs

Validate and score an account evidence record:

```bash
abm-engine evidence-validate /path/to/evidence.json
abm-engine evidence-score /path/to/evidence.json
abm-engine brief-build \
  --brief /path/to/campaign-brief.json \
  --evidence /path/to/evidence.json \
  --out /path/to/message-brief.md
```

Only evidence marked `approved` contributes to the prioritization score or the
generated message brief. That score is not purchase probability or proof of
buying intent. A built brief is ready for human review, not permission to send.

For every observation, preserve the source URL, access date, concrete evidence,
confidence, and the boundary between confirmed fact and interpretation. Review
the record before it informs any outbound work.

## 6. Run the tests

```bash
python -m unittest discover -s tests -v
```

## What this does not do

The public repository does not include credentials, contact enrichment, CRM
records, sending-platform state, private account history, or campaign launch
logic. Confirm that you are permitted to use and redistribute the signal
library before building on or republishing it.
