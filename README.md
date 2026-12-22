# WhatsApp

Lightweight, zero-dependency Python utilities for working with WhatsApp click-to-chat links and exported `.txt` chat histories.

## Features

- **Click-to-Chat Link Builder**: Normalize international phone numbers and generate valid `https://wa.me/` links with URL-encoded pre-filled text.
- **Exported Chat Stats**: Parse exported WhatsApp `.txt` logs and summarize message counts per participant.
- **Standard Library Only**: Works out of the box on Python 3.9+ without third-party packages.

## Quick Start

### 1. Generate a `wa.me` link

```bash
python3 wa_utils.py link "+1 415-555-0199" -m "Hello from WhatsApp utils!"
```

Output:

```text
https://wa.me/14155550199?text=Hello%20from%20WhatsApp%20utils%21
```

### 2. Analyze an exported chat file

```bash
python3 wa_utils.py stats chat_export.txt
```

## Project Structure

```text
.
├── .gitignore
├── README.md
└── wa_utils.py
```

## License

MIT
