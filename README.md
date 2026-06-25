# LoRA Txt Loader — ComfyUI Custom Node

A ComfyUI custom node that loads LoRA trigger words from a **local `.txt` file** — fully offline, fully customizable, no metadata dependency.

---

## How It's Different

Most existing LoRA loader nodes get trigger words from one of two sources:

- **Model metadata** baked into the `.safetensors` file (often incomplete or missing entirely)
- **Civitai API** — requires internet access, and only works for models publicly hosted on Civitai

**LoRA Txt Loader takes a different approach.**

You maintain a plain `.txt` file next to each LoRA, and the node reads from it directly. This means:

- Works completely **offline**
- Works for **self-trained models** that have never been uploaded anywhere
- Trigger words are **exactly what you wrote** — no guessing, no scraping
- You're in full control

---

## Features

- 📄 **Auto-loads trigger words** from a `.txt` file with the same name as the LoRA
- ✏️ **Editable text box** — modify trigger words directly in the node before running
- 🔄 **Auto-fills on LoRA switch** — when you select a different LoRA, the text box updates automatically
- ↩️ **Reset button** — one click to restore the original `.txt` content if you've edited it
- 📐 **Remembers node size** — manually resizing the node is preserved when switching LoRAs
- 🔌 **Drop-in replacement** for the native Load LoRA node — same inputs, same outputs, plus extras

---

## Installation

### Via ComfyUI Manager (recommended)
Search for `LoRA Txt Loader` in the ComfyUI Manager and install.

### Manual
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/kwokkakiu233/comfyui-lora-txt-loader
```
Restart ComfyUI after installation.

---

## Usage

### 1. Prepare your `.txt` files

Place a `.txt` file with the same base name as your LoRA in the same folder:

```
ComfyUI/models/loras/
├── my_character.safetensors
├── my_character.txt          ← trigger words go here
├── my_pose.safetensors
└── my_pose.txt
```

The `.txt` file can contain anything — single tags, comma-separated words, full prompt snippets, whatever works for your workflow.

### 2. Add the node

Find it under `loaders` → **LoRA Txt Loader**

### 3. Connect and use

| Input | Description |
|-------|-------------|
| `model` | Connect from checkpoint loader |
| `clip` | Connect from checkpoint loader |
| `lora_name` | Select your LoRA from the dropdown |
| `strength_model` | LoRA model strength |
| `strength_clip` | LoRA CLIP strength |
| `positive_prompt` | Auto-filled from `.txt`; edit freely |

| Output | Description |
|--------|-------------|
| `model` | Patched model |
| `clip` | Patched CLIP |
| `positive_prompt` | Your (edited) trigger words — connect to CLIP Text Encode |
| `lora_path` | Full path to the loaded LoRA file |

---

## Why a `.txt` file?

If you train your own LoRAs, you already know what triggers them — the metadata inside the file is often empty or auto-generated garbage. A plain text file is the simplest possible way to keep notes next to a model. No tools required, editable in Notepad, survives any model conversion or re-export.

---

## Requirements

- ComfyUI (Desktop or server version)
- Python 3.x (included with ComfyUI)
- No additional dependencies

---

## License

MIT
