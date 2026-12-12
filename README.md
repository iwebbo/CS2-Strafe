<p align="center">
 <img width="256" height="256" alt="CS2 Strafe" src="assets/cs2strafe-256.png" />
</p>

# CS2 Strafe — Counter-Strafe & Accuracy Analyzer

A native, single-file Windows tool to see exactly **why your first bullet hits or misses** in Counter-Strike 2. It reads your `.dem` files tick by tick: speed against the **34% accuracy threshold** of the weapon in hand, every key press / release / counter-strafe, mouse flicks, and a verdict for every shot. Then it turns the demo into a **real MP4 of your POV** (CS2 + HLAE + FFmpeg) and plays it frame by frame, synced to the analysis. Works on any demo, pro or not.

![Rust](https://img.shields.io/badge/Rust-DEA584?style=for-the-badge&logo=rust&logoColor=black)
![Dioxus](https://img.shields.io/badge/Dioxus-0.7-4EAA25?style=for-the-badge&logo=rust&logoColor=black)
![Windows](https://img.shields.io/badge/Windows_10%20%2F%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![CS2](https://img.shields.io/badge/Counter--Strike_2-F2A900?style=for-the-badge&logo=counterstrike&logoColor=black)
![Jenkins](https://img.shields.io/badge/Jenkins-CI-D24939?style=for-the-badge&logo=jenkins&logoColor=white)
---
[![Version](https://img.shields.io/badge/Version-v0.1.0-blue?style=for-the-badge&logo=github)](https://github.com/iwebbo/cs2-strafe/releases/tag/v0.1.18)
[![Changelog](https://img.shields.io/badge/Changelog-0.1.0-ff8800?style=for-the-badge)](CHANGELOG.md)
---

## Features

| Page | What it does |
|---|---|
| **Generate** | `.dem` → MP4 through CS2 + HLAE + FFmpeg, 64 fps (1 frame = 1 tick). Range around a shot (before/after), round X → Y, or the whole demo. 720p to 1440p, sound and HUD optional. POV locked on the chosen player; batch generation for the team or all 10 players. Queue with progress and cancel, then **Open in Analyze** already synced. |
| **Analyze** | Frame-by-frame player from 0.1× to 2×, tick-exact. Views: **Video**, **3D POV** (reconstructed from the demo) and **Radar**. Timeline with every shot and the accurate / inaccurate band. HUD overlay: speed, accurate or not, keys held. Full analysis panel synced to the current tick. |
| **Videos** | Every generated video next to your demos, each linked to its player; opens in Analyze already synced. |
| **Settings** | Light / dark theme, FR / EN, tool paths (HLAE, FFmpeg), live CS2 control. |
| **Live CS2** | *Open the demo in CS2* drives the game from the tool (pause, go to tick, speed, player view) while speed and the 34% threshold stay synced in the GUI. |
| **HTML export** | Self-contained report: *Evolution and charts* round by round (scores, stops, counter-key, mouse), and *Per-shot history* with the speed curve against 34%, keys, ms log and the `demo_gototick` command. |

## What is measured, per shot

| Metric | Definition |
|---|---|
| Speed at shot | Horizontal speed at the shot tick, in u/s and in % of the weapon max speed |
| Accurate | Speed ≤ 34% of max (AK 73 u/s, M4 76, pistols 81, scoped AWP 34) |
| Technique | Counter-strafe / Release only / A+D together / Moving shot / Standing / Airborne |
| Counter-key → click | Delay between the counter-key press and the shot |
| Counter-key duration | Hold time of the counter-key (ref. 60-100 ms from full speed) |
| Accurate → click | Time between dropping under the threshold and the click (ideal 0-80 ms) |
| Too early by | Inaccurate shot: how much longer you should have waited |
| Real vs optimal stop | Actual stop time vs a perfect counter-strafe (CS2 physics: `sv_accelerate 5.5`, `sv_friction 5.2`, `sv_stopspeed 80`) |
| Flick / overshoot | Angular speed peak before the shot, overshoot and correction (deg) |
| Crosshair → head | Angle to the closest enemy head at the shot and 250 ms before (no visibility test: indicative) |

Each shot gets a 0-100 score (60 pts movement, 40 pts mouse). Keys are read from **sub-tick commands** at their exact time; when a demo has none, they are inferred from acceleration and shown in **orange** (~98% correct on real demos). A key held less than 15.6 ms is not recorded by the demo.

## Install & run

Download `cs2strafe-x86_64-<version>.exe` from the [releases / packages](http://gitea.aecoding.local:3000/kiki/-/packages/generic/cs2strafe) and check it against `SHA256SUMS`. No installer.

- **Requirements**: Windows 10 / 11 with the Microsoft Edge WebView2 runtime (preinstalled on Windows 11).
- Double-click the exe or drop `.dem` files on it: the window opens. `cs2strafe version` prints name, version, features and target.
- **Video generation** needs Steam running and CS2 closed. Ship the tools next to the exe:

```
cs2strafe.exe
tools\hlae\HLAE.exe            (+ x64\AfxHookSource2.dll, shipped with HLAE)
tools\ffmpeg\ffmpeg.exe        (or tools\ffmpeg\bin\ffmpeg.exe)
```

Detection order: manual choice (Settings) › bundled `tools\` › env vars / Steam / usual paths / PATH.

### CLI

```bash
cs2strafe players match.dem                          # list players
cs2strafe analyze match1.dem match2.dem -p MyName    # console report
cs2strafe analyze ./demos/ -p 7656119... -f html -o report.html
cs2strafe extract match.dem -o match.json            # JSON cache (instant re-analysis)
cs2strafe record match.dem -p MyName --from 20000 --to 40000
cs2strafe inspect match.dem                          # network fields / key source after a CS2 patch
cs2strafe console                                    # console mode
```

## Languages & themes

- **UI language**: French (default) and English, switchable in the sidebar or *Settings › Language*; saved. First launch: `CS2STRAFE_LANG=en|fr`. GUI, advice and HTML report follow the language (the CLI stays in French).
- **Theme**: macOS-style light / dark, switch at the bottom of the sidebar; saved.

## Data

| Path | Content |
|---|---|
| `%APPDATA%\.cs2strafe-lang` | UI language |
| `%APPDATA%\cs2strafe\` | theme, tool paths, settings |
| `<demo folder>\*.mp4` + `meta.json` | generated videos, with player and tick range for auto-sync |

## Build

```bash
cargo xwin build --release --target x86_64-pc-windows-msvc   # full exe with GUI
cargo test --no-default-features --features demo              # Linux CI, no GUI
```

Name, version and icon: `display-name` in `[package.metadata.cs2strafe]`, `version` in `[package]` (and `BASE_VERSION` in the `Jenkinsfile`), exe name in `[[bin]]`. The Windows icon and VERSIONINFO are generated by `build.rs` from `assets/cs2strafe.ico`, with no external tool. A `vX.Y.Z` tag builds on Jenkins and creates the Gitea release from `CHANGELOG.md`.

---
### Demo
> **Screenshots**:
![AnalyseVideo](docs/gui-video-vita.png)
![Analyze](docs/gui-video-vita2.png)
![Generate](docs/gui-generer-sombre.png)
![3D view](docs/gui-vue3d.png)
