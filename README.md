# Brain-Dump to Action Plan (Voice-to-Task Agent)

A voice-first anti-procrastination tool built for the **Stop Procrastinating** track of the **Sarvam AI Year-End Hackathon** (`#SarvamYearEndHackathon`).

> **Status:** Initial commit / Work in progress

## Overview

When you have too many pending tasks, deciding where to start often leads to avoidance. This project turns a short, unstructured voice note (in English, Indian languages, or code-mixed speech like Tanglish/Hinglish) into a simple, prioritized list with one small **5-minute first step** to help you get started.

## Planned Workflow

The application uses a three-step Sarvam AI pipeline:

1. **Saaras v4 (`saaras:v4` — Speech-to-Text):** Transcribes a recorded or uploaded voice clip into text.
2. **Sarvam 105B (`sarvam-105b` — LLM):** Extracts tasks from the transcript, orders them by priority, and suggests a concrete 5-minute starter step for each.
3. **Bulbul v4 Flash (`bulbul:v4-flash` — Text-to-Speech):** Reads out a short spoken nudge pointing to the first task to tackle.

## Project Goals (MVP)

- [ ] Accept a voice recording or audio file upload (`.wav` / `.mp3`)
- [ ] Transcribe speech using Saaras v4
- [ ] Generate a structured JSON action plan using Sarvam 105B
- [ ] Display the ranked task list and 5-minute first step on screen
- [ ] Play a brief spoken prompt for the top task using Bulbul v4 Flash

## Setup (Local)

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```

2. Create a `.env` file in the project root (do **not** commit this file):
   ```env
   SARVAM_API_KEY=your_sarvam_api_key_here
   ```

3. Make sure `.env` is listed in `.gitignore` **before** committing any changes.
4. *(Dependency install and run commands will be added once the stack is set up.)*

## Tech Stack

- **AI APIs:** Sarvam AI (`saaras:v4`, `sarvam-105b`, `bulbul:v4-flash`)
- **App / Backend:** *TBD (to be updated during the build sprint)*

## Note

This repository is part of a 5-day hackathon build (Dec 25–30, 2026). Features and documentation will be updated incrementally across daily commits.
