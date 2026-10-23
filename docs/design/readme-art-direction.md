# README Art Direction & Image Placement Map
## The Archaeology of Intelligence — A Philosophical Engineering Profile

**Document Purpose:** This document defines the section-by-section art direction, visual placement, narrative purpose, and material language for the complete upgrade of `https://github.com/shaikimthiyas/shaikimthiyas`.

---

## 1. Visual Identity & Palette Foundation

| Token | Hex | Role |
|---|---|---|
| **Obsidian** | `#10120F` | Dominant dark canvas and ambient background |
| **Basalt** | `#191C18` | Secondary dark panels, card bodies, and tonal depth |
| **Limestone** | `#D9D2C2` | Primary light typography for headings and statements |
| **Archival Paper** | `#E9E2D3` | Selected high-contrast editorial parchment panels (inscriptions, Q04 answer) |
| **Graphite** | `#77766D` | Subdued annotations, metadata, and secondary narrative text |
| **Mineral Green** | `#718765` | Restrained natural accent for Cambium / Mycelium / connection lines |
| **Deep Forest** | `#354C38` | Structural grounding and subtle architectural frames |
| **Oxidized Bronze** | `#A27C50` | Rare celestial highlights and temporal astrolabe accents |
| **Faint Rule** | `#393B34` | Precision hairpins, divider rules, and grid markers |
| **Warm White** | `#F5F3EC` | High-priority display copy and monument titles |

---

## 2. Narrative Engine Progression

```text
QUESTION          →  01 / The Questions That Remain (6 existential questions)
  ↓
OBSERVATION       →  02 / The Observer's Manuscript (Paragraph A)
  ↓
INFERENCE         →  02 / The Observer's Manuscript (Paragraph B — The Connection Answer)
  ↓
CONVERGENCE       →  03 / The Convergence Mark (Perspective + Inference + Implementation)
  ↓
CONNECTION        →  04 / The Philosophy of Connection (9 Conceptual Instruments)
  ↓
IMPLEMENTATION    →  05 / The Engineering Workshop (Ideas are interesting. Systems make them testable.)
  ↓
EVIDENCE          →  06 / The Artifacts: Monuments in Progress (Cambium, Meridian/Horologium, Mycelium)
  ↓
CALIBRATION       →  12 / The Calibration Chamber & 13 / The Geological Record
  ↓
RESOLUTION        →  15 / The Closing Inscription (THE WORK IS THE ARGUMENT.)
```

---

## 3. Section-by-Section Placement Map

| Sec # | Narrative Purpose | Primary Visual | Image Type | Image Position | Relative Scale | Text Relationship | Dominant Material | Transition to Next Section | Desktop Layout | Mobile Layout | Accessibility Notes | Asset Filename |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **00** | The Artifact Awakens (Identity & Inscription) | Winged Classical Figure + Inscription Monolith | Wide Vector SVG Banner | Header Top | 100% (max 1040px) | Carries title, roles, and core thesis; followed by native text | Obsidian `#10120F` + Limestone | Leads to the existential questions | Wide 2.6:1 banner; figure on right, inscription on left | Stacks gracefully; high-contrast title legible | Text alternative: "The Archaeology of Intelligence — Imthiyas: Human × Nature × Beyond" | `assets/hero-archive.svg` |
| **01** | The Questions That Remain | Asymmetric Editorial Newspaper Fragments | SVG Editorial Panel + Native Markdown | Center / Spread | 100% width | 6 open questions; Q01 & Q05 major anchors; Q04 highlighted | Archival Paper `#E9E2D3` & Basalt `#191C18` | Leads to Observer's Manuscript | Asymmetric grid of question clippings with varied widths | Vertical stacked newspaper column | Full text readable in DOM; image has complete text transcription in alt | `assets/questions-composition.svg` |
| **02** | The Observer's Manuscript | Classical Sculpted Face Fragment (Gazing Inward) | Transparent PNG Cutout + Archival Parchment Panel | Flanking Left / Inline Panel | Medium (200px bust; full-width parchment for Para B) | Paragraph A (Observation), Para B on Archival Paper, Para C beside face, Para D transition | Basalt, Ink, Archival Paper | Leads to the Convergence Mark | 2-column spread with inset parchment box for connection answer | Single flowing column with paper callout | Alt text: "Sculpted classical face fragment in chiaroscuro lighting" | `assets/face-fragment-tight.png` |
| **03** | The Convergence Mark | Tri-fold Convergence Emblem (Perspective + Inference + Implementation → Evidence → Calibration) | Vector SVG Glyph | Center | Small / Monolithic (180px) | Centered signature mark with concise formula caption | Oxidized Bronze `#A27C50` & Limestone | Transitions from philosophy to methodology | Centered monument symbol with subtle bracket lines | Centered clean glyph | Alt text: "Convergence Mark: Perspective, Inference, Implementation meeting at Evidence with Calibration notch" | `assets/convergence-mark.svg` |
| **04** | The Philosophy of Connection | Nine Conceptual Instruments (Perspective → Calibration) | Custom Vector Grid SVG | Center / Wide | Wide (900px) | 9 concepts with symbols and core questions | Graphite, Mineral Green, Limestone | Sets up the Engineering Workshop | 3×3 or horizontal sequence of architectural notation marks | 1-column list with glyphs | Alt text: "Conceptual sequence of nine instruments: Perspective, Inference, Conversations, Migrations, Diffusion, Inertia, Signal/Noise, Interference, Calibration" | `assets/nine-concepts.svg` |
| **05** | The Engineering Workshop | Michelangelo Creation of Adam Hands (Framing Method) | Split Transparent PNGs (Left & Right Hands) | Flanking Left & Right of Method Map | Medium-Small (150px each hand) | Two hands frame: "Ideas are interesting. Systems make them testable." | Marble, Graphite, Basalt | Leads to the Artifacts | 3-column table: Left hand, central lifecycle & area cards, Right hand | Hands center-stacked above and below lifecycle | Alt text: "Hands of Creation framing the Observe-Model-Construct-Evaluate-Refine engineering lifecycle" | `assets/hand-left.png`, `assets/hand-right.png`, `assets/method-map.svg` |
| **06.1** | Artifact 01: Cambium Research | Branching Root Network & Botanical Specimen Study | Vector SVG Banner + Airborne Figure | Wide Header + Right Flank | Wide (100%) + Medium Cutout (180px) | Research intelligence, grounded RAG, entity graphs, evaluation | Mineral Green `#718765`, Vellum, Deep Forest | Transitions to Meridian Sync | Wide banner followed by 2-column description and airborne figure | Single column with inline banner | Alt text: "Cambium Research intelligence banner with botanical root network and evidence nodes" | `assets/artifact-cambium.svg`, `assets/falling-figure-tight.png` |
| **06.2** | Artifact 02: Meridian Sync & Horologium | Celestial Astrolabe, Armillary Lines & Temple Ruins | Vector SVG Banner + Corinthian Temple Cutout | Wide Header + Left Flank | Wide (100%) + Medium Cutout (170px) | Temporal telemetry, IANA zones, distributed timing, high reliability | Oxidized Bronze `#A27C50`, Basalt, Limestone | Transitions to Mycelium | Wide banner followed by 2-column temple ruin and systems description | Single column with inline banner | Alt text: "Horologium & Meridian Sync celestial astrolabe temporal telemetry banner" | `assets/artifact-horologium.svg`, `assets/temple-ruins-tight.png` |
| **06.3** | Artifact 03: Mycelium | Interconnected Living Fungal Network & Knowledge Nodes | Vector SVG Banner + Crowned Philosopher Bust | Wide Header + Left Flank | Wide (100%) + Medium Cutout (190px) | Community ecosystems, knowledge sharing, human-centered product | Mineral Green, Graphite, Limestone | Grounds on the Colosseum Foundation | Wide banner followed by 2-column description with philosopher bust | Single column with inline banner | Alt text: "Mycelium knowledge sharing and community growth network banner" | `assets/artifact-mycelium.svg`, `assets/crowned-bust-tight.png` |
| **06.4** | The Artifact Standard & Monument | Roman Colosseum Architectural Cutout | Transparent PNG Cutout | Center Monument | Large (420px) | Grounds the 6-point Artifact Standard (Problem, State, Architecture, Decisions, Verification, Reproducibility) | Weathered Limestone & Shadow | Leads into the Connection Engine | Centered architectural etching with expandable criteria dossier | Scaled proportionally (max-width 100%) | Alt text: "Roman Colosseum architectural cut-out representing structural load and durability" | `assets/colosseum-tight.png` |
| **07** | The Connection Engine | Systematic Relational Topology Diagram | Vector SVG System Map | Center | Wide (900px) | Shows how Cambium, Meridian/Horologium, and Mycelium connect to shared questions | Mineral Green, Bronze, Graphite | Prepares the technical capability inventory | Centered diagram with explanatory callouts | Responsive SVG scaling | Alt text: "Connection engine mapping relationships between research, time systems, community, and core philosophy" | `assets/connection-engine.svg` |
| **08** | The Material Index | Categorized Technical Index & Artisan Beard Fragment | Vector SVG Header + Transparent Cutout | Flanking Left + Right Grid | Small Cutout (160px) + Clean Matrix | Programming, Backend & Data, AI Engineering, Systems & Product, Tools | Basalt, Monospace, Limestone | Leads to Working Notebook | 2-column: Artisan beard on left, categorized technical skills on right | Clean responsive vertical list | Alt text: "Classical sculpted beard fragment beside technical practice index" | `assets/technical-index.svg`, `assets/beard-fragment-tight.png` |
| **09** | The Working Notebook | Technical Field Observations & Small Experiments | Monospaced Dossier Panels | Left / Inline | Compact | Concise notes on agent orchestration, telemetry benchmarks, RAG evaluation | Obsidian & Graphite | Leads to Typographic Archive | Markdown code/quote blocks styled like archival field notes | Standard stacked view | Plain text accessible | Native Markdown |
| **10** | The Typographic Archive | Philosophical Lexicon (9 Core Words) | Integrated Typography Grid | Center / Inline | Compact | Evidence, Inference, Architecture, Emergence, Diffusion, Inertia, Signal, Interference, Calibration | Graphite & Limestone | Leads to Sound Archive | 3-column compact vocabulary grid | 1-column reading list | Semantic Markdown text | Native Markdown |
| **11** | The Sound Archive | Waveform Relic & Musical Phrasing Reflection | Vector SVG Waveform | Center | Medium (600px) | Note on music, phrasing, language, and cadence | Oxidized Bronze & Slate | Transitions into Calibration | Centered waveform with short reflection | Centered | Alt text: "Sound archive waveform in archival linework" | `assets/sound-archive.svg` |
| **12** | The Calibration Chamber | Passage on Continuous Revision & Current Focus | Editorial Callout | Center | Compact | Honest statement on learning, refining, and active focus disciplines | Obsidian `#10120F` | Leads to Geological Record | Text panel with bulleted active inquiries | Standard text | Plain text | Native Markdown |
| **13** | The Geological Record of Work | GitHub Activity Grid & Rhythm (The Geological Strata) | Dynamic Live SVG Charts | Center | Wide (100%) | "Not a measure of mastery. A record of returning to the work." | Mineral Green `#718765` & Bronze `#b18a5e` | Transitions to Correspondence | Centered contribution activity graph + rhythm bar in Obsidian palette | Scaled cleanly | Alt text: "Shaik Imthiyas GitHub contribution activity graph" | Live dynamic SVGs |
| **14** | Correspondence / Enquiry | Editorial Contact Monolith + Resting Angel | Transparent PNG Cutout + Badges | Flanking Right | Medium Cutout (180px) | Invitation to connect, LinkedIn, GitHub, email | Limestone & Vellum | Leads to final seal | 2-column: Invitation and badges on left, resting angel on right | Stacked gracefully | Alt text: "Pensive resting angel sculpture on stone plinth" | `assets/angel-resting-tight.png` |
| **15** | The Closing Inscription | Final Seal: "THE WORK IS THE ARGUMENT" | Custom Vector SVG Seal | Center | Wide (900px) | THE WORK IS THE ARGUMENT. Observe carefully. Connect deliberately. Build honestly. Calibrate continuously. HUMAN × NATURE × BEYOND. | Limestone, Bronze, Obsidian | Final closure | Monumental centered closing inscription with Convergence Mark | Clean centered scaling | Alt text: "The work is the argument. Build carefully. Leave evidence. Human × Nature × Beyond." | `assets/closing-inscription.svg` |

---

## 4. Sculpture Inventory & Symbolic Roles

1. **`assets/hero-archive.svg` / Winged Angel (`assets/angel-pointing-tight.png`)**:
   - *Role:* Awakening, aspiration, unfinished inquiry.
   - *Placement:* Section 00 (Hero).
2. **`assets/face-fragment-tight.png`**:
   - *Role:* Inward gaze, observation, looking beneath visible interfaces.
   - *Placement:* Section 00 / 02 (Thesis & Manuscript).
3. **`assets/hand-left.png` & `assets/hand-right.png`**:
   - *Role:* The Creation of Architecture: human intent reaching toward computational execution.
   - *Placement:* Section 05 (Engineering Workshop).
4. **`assets/crowned-bust-tight.png`**:
   - *Role:* Sovereignty of thought, crowning first principles over tool accumulation.
   - *Placement:* Section 02 / 06.3 (Philosophy & Mycelium).
5. **`assets/temple-ruins-tight.png`**:
   - *Role:* Structural invariance, ancient timekeeping monuments, temporal durability.
   - *Placement:* Section 06.2 (Horologium / Meridian Sync).
6. **`assets/falling-figure-tight.png`**:
   - *Role:* Ascension of inquiry, exploratory flight through uncharted knowledge spaces.
   - *Placement:* Section 06.1 (Cambium Research).
7. **`assets/colosseum-tight.png`**:
   - *Role:* Monumental infrastructure built to bear continuous load.
   - *Placement:* Section 06.4 (The Artifact Standard).
8. **`assets/beard-fragment-tight.png`**:
   - *Role:* The master artisan / classical thinker watching over technical foundations.
   - *Placement:* Section 08 (Material Index).
9. **`assets/angel-resting-tight.png`**:
   - *Role:* Quiet reflection, contemplation of completed work, closing the folio.
   - *Placement:* Section 14 (Correspondence).

---

## 5. Architectural Quality Checks
- All assets reside in `assets/` relative to root.
- SVGs must render cleanly on dark obsidian `#10120F` without clipping.
- Every external link points to real public repositories or verifiable endpoints.
- Markdown maintains semantic heading hierarchy: `<h1>` for title, `<h2>` for folio sections, `<h3>` for subsections.
- Tables use `border="0"` and transparent background styling for borderless editorial floats.
