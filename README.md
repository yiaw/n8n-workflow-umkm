<p align="center"><img src="assets/logo.svg" alt="n8n-workflow-umkm logo" width="96"></p>

# n8n-workflow-umkm

Ready-to-import n8n workflow examples for Indonesian small businesses (UMKM): FAQ chatbot, order logging, and customer follow-up reminders.

![License MIT](https://img.shields.io/badge/license-MIT-green) ![n8n](https://img.shields.io/badge/n8n-workflows-orange)

## Features

| Folder | Workflow | Purpose |
| --- | --- | --- |
| `01-chatbot-faq` | FAQ chatbot webhook | Answers catalog, price, opening hours, and address questions from sample data |
| `02-pencatatan-order` | Order logging to spreadsheet | Receives order webhooks and records them in Google Sheets |
| `03-pengingat-follow-up` | Customer follow-up reminder | Filters customers who need a follow-up each working day |

Each folder contains an importable `workflow.json` and its own README with purpose, import steps, placeholders to replace, and limitations. All product names, prices, addresses, contacts, and IDs are placeholders, not real business or customer data.

## Usage

1. Open your n8n instance and create a new workflow.
2. Choose **Import from File** from the top-right menu.
3. Select `workflow.json` from the folder you want.
4. Read that folder's README and replace every placeholder before activating.
5. Test with sample data first, verify the result, then use it with real customers.

## How it works

Each workflow is a small, self-contained n8n graph: a webhook or schedule trigger, simple data shaping, and one output step. Credentials live only in your n8n Credentials menu, never in the workflow files.

## Limitations

These are starting examples, not production systems. Before real use, add webhook authentication, price validation against a trusted catalog, error handling, and customer-data privacy rules. Never commit real credentials, customer numbers, or spreadsheet IDs to a public repository; if one leaks, revoke it, deleting the commit is not enough.

## License

MIT. See [LICENSE](LICENSE).

## Validating the examples

Before importing or publishing a workflow, run the bundled validator
(standard-library Python, no dependencies):

```bash
python3 tools/validate_workflows.py .
python3 -m unittest discover -s tests
```

It checks that every `workflow.json` parses, ships inactive, has unique
node names, only connects existing nodes, still carries the `GANTI`
credential and spreadsheet-id placeholders instead of real ids (including
cached spreadsheet name/URL fields n8n adds on export), and contains no
token-shaped strings.
