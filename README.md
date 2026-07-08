# Automated Copywriting & Tone Transformer

Project 2 — DecodeLabs Internship Generative AI (Batch 2026)

A simple CLI tool that takes a product name, a target platform, and a tone,
compiles them into a dynamic prompt template, and sends that prompt to a
Groq-hosted LLM to generate ready-to-use marketing copy. Temperature and
Top_P are exposed as flags so you can control how safe vs. creative the
output is.

## What it does

- Accepts `--product`, `--platform`, and `--tone` from the command line
- Builds a prompt using an f-string template, with platform-specific rules
  (LinkedIn stays professional and under 150 words, Instagram adds hashtags,
  Email gets a subject line + CTA)
- Calls the Groq API to generate the final copy
- Lets you tune `--temperature` and `--top_p` to control creativity

## Requirements

- Python 3.9+
- A Groq API key (get one free at [console.groq.com](https://console.groq.com))

## Setup

1. Clone or download this repo.
2. Install dependencies:
   ```
   pip install groq python-dotenv
   ```
3. Create a `.env` file in the same folder as `copywriterr.py` and add your key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
   (Never commit your real `.env` file — see the `.gitignore` note below.)

## Usage

```
python copywriterr.py --product "Wireless Earbuds" --platform Instagram --tone witty
```

Optional flags:

```
python copywriterr.py --product "CloudSync Pro" --platform LinkedIn --tone professional --temperature 0.3 --top_p 0.9
```

| Flag            | Required | Default | Notes                                   |
|-----------------|----------|---------|------------------------------------------|
| `--product`     | yes      | -       | Name of the product                     |
| `--platform`    | yes      | -       | `LinkedIn`, `Instagram`, or `Email`      |
| `--tone`        | yes      | -       | e.g. witty, professional, friendly       |
| `--temperature` | no       | 0.7     | 0.0 (safe/consistent) to 1.0 (creative)  |
| `--top_p`       | no       | 1.0     | Nucleus sampling, 0.0 to 1.0             |

## Example output

```
---- Generated Copy ----
Ditch the drama of tangled cords and upgrade to our Wireless Earbuds!
They're so easy to use, you'll wonder how you ever managed without them.
#WirelessEarbuds #EarbudGoals #MusicToMyEars
```

## Project structure

```
copyw/
├── copywriterr.py     # main script
├── .env               # your Groq API key (not committed to GitHub)
└── README.md
```

## Notes

- The `.env` file should never be pushed to GitHub since it holds your private API key — see upload steps below for how to keep it out.