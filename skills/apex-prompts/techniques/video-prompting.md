# Video Prompting Craft & Motion Direction Engine

This guide encodes cinematic motion design and prompt engineering for generative AI video engines: **Runway Gen-3 Alpha, OpenAI Sora, Kling AI, Luma Dream Machine, Google Veo, and Higgsfield**.

---

## 1. The 3-Stage Temporal Prompt Architecture

Unlike static images, video generation requires orchestrating **motion over time**. Prompts that simply describe a scene result in static visuals or chaotic morphing. Structure every video prompt into 3 temporal beats:

```markdown
[BEAT 1: INITIAL FRAME & LIGHTING]
An extreme close-up of a founder's eyes illuminated by the cold blue glow of a terminal monitor. Cinematic chiaroscuro lighting, shallow depth of field (85mm f/1.4).

[BEAT 2: CAMERA MOTION & PHYSICAL ACTION]
The camera executes a smooth, continuous dolly-out while pulling back through a modern glass office partition. The founder types deliberately; subtle steam rises from a nearby coffee mug, drifting naturally without morphing.

[BEAT 3: RESOLVING COMPOSITION]
The camera settles into a wide cinematic master shot showing the bustling glass-walled development studio at night, with city lights out of focus in the background.
```

---

## 2. Cinematic Camera Mechanics & Vocabulary

Use exact industry cinematography terms to steer model camera engines:

| Camera Movement | Technical Directive | Emotional / Narrative Impact |
|---|---|---|
| **Slow Dolly-In** | `Smooth continuous push-in toward the subject's face at 24fps.` | Building psychological tension, focus, or revelation. |
| **Pull-Back Reveal** | `Camera dollies out slowly, expanding the field of view to reveal the full environment.` | Contextual realization, scale, or isolation. |
| **Orbit / Arc Shot** | `A smooth 180-degree clockwise orbital tracking shot around the subject.` | Heroic grandeur, 3D spatial grounding. |
| **Tracking / Follow** | `Low-angle Steadicam tracking shot moving parallel with the subject's walking stride.` | Momentum, urgency, immersion. |
| **Rack Focus** | `Rack focus shifting smoothly from the foreground glass droplets to the approaching figure.` | Directing audience attention between narrative planes. |
| **FPV Drone Dive** | `Fast-paced downward dive following the vehicle's trajectory before leveling out.` | High-energy kinetic impact. |

---

## 3. Maintaining Temporal Consistency & Physics

AI video models fail when environmental physics are unspecified. Always specify:
1. **Pacing & Speed:** `"Fluid, natural motion at real-time playback speed. Zero slow-motion stutter or unnatural temporal acceleration."`
2. **Environmental Interaction:** Describe fluid dynamics, fabric movement, and light sources:
   - *"The coat hem flutters naturally in the rain; water droplets splash realistically against the concrete without flickering."*
3. **Negative Video Guardrails:**
   - Prohibit morphing: `"Zero morphing artifacts, no phantom limbs appearing, no sudden face transformations, no temporal distortion, no stuttering frame drops."`
