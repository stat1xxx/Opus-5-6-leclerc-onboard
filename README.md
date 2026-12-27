# Would you have gone left?

*30 seconds of Charles Leclerc's helmet cam, Abu Dhabi 2021. Opus 5.6 drew every route he could have taken and scored each one. 8 decisions, 6 of them the safest line on the map, drive score 87. His worst call wasn't in a corner: it was the straight, at 293 km/h.*

| Film | What it does |
|---|---|
| [![preview](media/preview.webp)](media/opus-leclerc-onboard.mp4) | Opus 5.6 tracks the cars ahead (Pérez, Sainz, Bottas, Norris) with distances, fans out three possible lines at every decision point, puts a danger score on each, marks the one Leclerc actually took, and keeps a running drive score. |

**Contents** · [Abstract](#abstract) · [Findings](#findings) · [1. Background](#1-background) · [2. Methods](#2-methods) · [3. Results](#3-results) · [4. Checks](#4-checks) · [5. Community review](#5-community-review) · [6. Limitations](#6-limitations) · [Reproduce it](#reproduce-it) · [FAQ](#faq) · [Statements](#statements) · [References](#references)

---

## Abstract

Formula 1 teams employ entire departments to second-guess every metre a driver covers, with telemetry, simulators and strategy software. Opus 5.6 was given none of that, just a 30-second onboard clip.

The clip is cut into eight phases: launch, braking, three corners, a flat-out straight, the hairpin and the exit. At each one Opus 5.6 lays out three candidate lines and rates each for danger from what the camera can see: the gap to the car ahead, the room on either side, and how much grip the line leaves. Speed is read straight off the steering-wheel display.

Leclerc took the lowest-danger line in **6 of 8** phases. Twice he did not. At the launch, the left was open (4 %) and he tucked in behind Sainz (10 %). On the straight, at **293 km/h**, he sat in Sainz's slipstream (39 %) with a clear lane on the left (9 %). That straight is his worst phase, **60**. The corners are all 86 or better.

## Findings

| # | Question | Answer | Evidence |
|---|---|---|---|
| F1 | Decision phases | **8** | `data/phases.csv` |
| F2 | Safest line taken | **6 of 8** | `data/verify.py` |
| F3 | Drive score | **87** (mean of phases 86.5) | final card, `data/verify.py` |
| F4 | Best phases | **Hairpin 94, Exit 94, Turn 3 93** | Fig. 1 |
| F5 | Worst phase | **Flat out, 60** | Fig. 1, Table 2 |
| F6 | Top speed | **293 km/h** | `data/speed.csv`, Fig. 3 |

---

## 1. Background

*Table 1. Setting.*

| Item | Value |
|---|---|
| Driver | Charles Leclerc, Ferrari |
| Race | Abu Dhabi Grand Prix 2021, Yas Marina |
| Footage | helmet / onboard camera, 30 s, edited across the opening phases |
| Cars tracked | Pérez, Sainz (teammate), Bottas, Norris |
| Inputs | video only: no telemetry, no team radio |

## 2. Methods

```mermaid
flowchart LR
    A[onboard video] --> B[cars ahead<br/>name + distance]
    A --> C[speed from<br/>wheel display]
    B --> D[3 candidate lines<br/>per phase]
    D --> E[danger per line<br/>gap · side room · grip]
    E --> F[line he took<br/>vs safest line]
    C --> F
    F --> G[phase score]
    G --> H[drive score 87]
```

- **Candidate lines.** At each phase three lines are drawn on the track: typically left, the driver's line, and right or wide.
- **Danger.** A model of what the camera shows: distance to the car ahead, free space on either side, and how much grip the line leaves. Shown as a percentage, green under 30 %, amber to 60 %, red above.
- **Phase score.** How the chosen line compares with the alternatives, out of 100.
- **Drive score.** Runs live through the clip and settles at 87.
- **Palette pass** (`code/recolor.py`). Green in the HUD was recoloured to cyan for this release; amber and red were left alone.

## 3. Results

![Fig. 1](figures/01-scores.png)
*Fig. 1. Score by phase. The two gold bars are the two times he didn't take the safest line. One of them is the start, which is forgivable. The other is the straight, which is where nobody expects to lose points.*

*Table 2. Each decision (`data/phases.csv`).*

| Phase | Speed | His line | Danger | Safest line | Danger | Score |
|---|---|---|---|---|---|---|
| Launch | 22 km/h | behind Sainz | 10 % | go left | 4 % | 86 |
| Braking | 193 km/h | hold line | 34 % | hold line | 34 % | 87 |
| Turn 1 | 119 km/h | middle, between Bottas and Sainz | 21 % | middle | 21 % | 92 |
| Turn 2 | 216 km/h | hold line | 40 % | hold line | 40 % | 86 |
| Turn 3 | 228 km/h | inside line | 17 % | inside line | 17 % | 93 |
| Flat out | 293 km/h | Sainz's slipstream | 39 % | go left | 9 % | **60** |
| Hairpin | 152 km/h | inside, side by side with Sainz | 16 % | inside | 16 % | 94 |
| Exit | — | — | — | — | — | 94 |

![Fig. 2](figures/02-routes.png)
*Fig. 2. Danger of all three lines in each phase, with his choice outlined. In five of seven phases his bar is the shortest. On the straight it's four times taller than the empty lane next to it.*

![Fig. 3](figures/03-speed.png)
*Fig. 3. Speed read off the wheel at sampled frames. The clip is edited, so the line joins readings from different moments rather than one continuous lap.*

## 4. Checks

| Check | Result |
|---|---|
| "Took safest line" matches the route snapshots | yes, all phases (`python data/verify.py`) |
| Mean of phase scores vs drive score | 86.5 vs 87 |
| Top speed on the wheel | 293 km/h at 00:22.6 |
| Danger values are live, so they drift within a phase | yes; snapshot times are in `routes.csv` |

## 5. Community review

| Reviewer | Comment | Response |
|---|---|---|
| Race engineer | "Slipstream is free speed." | It is also 39 % danger at 293 km/h. |
| Ferrari fan | "87 is harsh." | The corners say 92–94. The straight disagrees. |
| Sainz | — | Was used as a windbreak for 3.5 seconds. |
| Leclerc | "Would you have gone left?" | That's our line. |

## 6. Limitations

- **Staged concept.** "Opus 5.6" is used here as a fictional model name for the film. The HUD, the lines, the danger scores and the drive score are the film's design.
- **Danger is a model, not a measurement.** It is based on what one camera sees, not on telemetry, tyre data or what Leclerc knew from the pit wall.
- **Edited footage.** The phases come from an edited onboard, not one continuous lap.
- **Hindsight.** Every line looks obvious once it's drawn in green.
- **Footage rights.** The onboard video belongs to Formula 1.

## Reproduce it

```bash
pip install -r requirements.txt
python data/verify.py
python figures/make_figures.py
python code/recolor.py run        # palette pass on the source film (in.mp4)
```

| Folder | Contents |
|---|---|
| [`code/`](code) | palette pass and watermark |
| [`data/`](data) | phases, route snapshots and speed readings as CSV, with a verify script |
| [`figures/`](figures) | figures and their script |
| [`media/`](media) | the film, a preview and stills |

## FAQ

**Is this real telemetry?** No. Everything here is read off the video and the film's overlay.

**Why is the straight his worst phase?** Because the empty lane on the left was four times safer than Sainz's gearbox.

**Would you have gone left?** Opus 5.6 would have.

## Statements

**Author contributions.** Opus 5.6: lines, danger scores, drive score. stat1xxx: concept, film, release.
**Funding.** None.
**Data availability.** Everything is in this repository.

## References

1. Formula 1. Abu Dhabi Grand Prix 2021, onboard footage, Charles Leclerc.

---

<sub>Staged concept. "Opus 5.6" is a fictional model name used for this film; the HUD, lines and scores are the film's design, read back into the CSVs here. Onboard footage © Formula 1.</sub>
