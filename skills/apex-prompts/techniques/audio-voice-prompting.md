# Audio & Voice Prompting Craft

This guide encodes prompt engineering for generative voice and audio engines: **ElevenLabs (Voice Direction & Design), Suno AI, and Udio (Music Generation)**.

---

## 1. ElevenLabs Voice Direction & Speech Synthesis

ElevenLabs text-to-speech models respond to punctuation, phonetic spelling, and emotion pacing tags:

### A. Pacing & Cadence Control
- **Ellipses (`...`):** Inserts a natural thoughtful pause.
- **Em-dashes (`—`):** Creates an abrupt parenthetical beat.
- **ALL CAPS:** Increases vocal energy, pitch emphasis, and volume.
- **Phonetic Spelling:** Use phonetic respelling for tricky brand names or jargon (e.g. *"Scribe-NOH-voh"*).

### B. Voice Design Prompts (Voice Generation)
When creating custom AI voice personas via text prompts, specify:
1. **Demographic & Accent:** Age, gender, regional accent (e.g. *"30-something male with a neutral, crisp Pacific Northwest accent"*).
2. **Timbre & Texture:** Warm, resonant, gravelly, baritone, breathy, bright, deep.
3. **Delivery Style:** *"Conversational, authoritative, calm, natural podcast pacing with authentic breath pauses."*

---

## 2. Music Generation Prompting (Suno & Udio)

Generative music models require structural bracket tags and acoustic style tokens:

### A. Genre & Acoustic Descriptors
Combine 3–5 specific tags rather than broad adjectives:
- *Good:* `Lo-Fi Hip Hop, 85 BPM, warm Rhodes piano, vinyl crackle, mellow bassline, relaxed groove`
- *Bad:* `Good chill music`

### B. Structural Arrangement Tags
Wrap song sections in square brackets to guide arrangement and transition:
```
[Intro: Soft ambient synth pad and filtered drums]
[Verse 1: Clean electric guitar riff, steady kick drum, laid-back vocal]
[Pre-Chorus: Rising snare build, sweeping bass filter]
[Chorus: Full energy, layered vocal harmonies, punchy bass, bright synths]
[Bridge: Stripped down acoustic guitar and intimate vocal]
[Outro: Fade out on piano chords and subtle reverb]
```
