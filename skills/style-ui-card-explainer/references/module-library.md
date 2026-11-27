# Smart UI-Card Explainer — 12-Module Beat Library

Choose the module strictly by the **semantic beat type** of the spoken line. Never repeat the same module twice in a row. Always match spoken counts (`N items spoken = N items shown`) and spoken order (never reveal item 2 before it is spoken).

| Beat Type | Visual Module | Implementation Rules |
| :--- | :--- | :--- |
| **Steps / "3 ways" / "first, second"** | Numbered list card | Yellow/accent numbered badges, staggered row reveal (`0.08 s`), one row per spoken step. |
| **Right vs Wrong / Before vs After / A vs B** | Split comparison cards | Two side-by-side (16:9) or stacked (9:16) cards with semantic `--success` check and `--error` cross headers. |
| **New term or concept** | Definition card | Bold Arabic term + 1-line definition (`<= 12 words`) + crisp real-life analogy icon (`media-use`). |
| **Tool, product, or company** | Logo showcase chip | Resolve real brand logo via `media-use` (`--type logo`) — **never hand-draw logos** — paired with a 1-line role label. |
| **Number or statistic** | Big count-up / mini chart | Deterministic GSAP count-up to exact spoken number + short unit label; animated bar/line chart if a series is spoken. |
| **Prompt, command, or code** | Terminal / chat window | Rebuilt macOS/CLI/chat card with `dir="ltr"`, `JetBrains Mono`, deterministic character/line reveal synced to speech. |
| **Process or workflow** | Node-and-arrow flow | 3–5 clean pill nodes connected by animated SVG arrows drawing left-to-right or right-to-left (RTL flow) on trigger words. |
| **Scores or ratings** | Animated metric bars | Horizontal progress/score rows filling smoothly from `0` to spoken value with exact numeric badges. |
| **Warning or mistake** | Red alert chip/card | Tinted `--error` header + crisp warning icon + subtle `±4 px` damped shake on entrance (`0.3 s`). |
| **Question** | Kinetic `؟` + answer reveal | Oversized Arabic question mark `؟` + short question headline, morphing into the answer card when answered. |
| **Chapter change** | Chapter title card | Clean full-canvas breather card with chapter number badge (`01`, `02`, ...) + bold 2–5 word title + subtle SFX hit. |
| **Opinion, story, emotion, CTA** | Full-screen Speaker Scene | Return speaker to full screen; pop `1–3` floating keyword chips or highlighter pills on punchlines. |

## Deterministic HyperFrames Checklist for UI-Card Scenes

- Register one paused GSAP timeline per sub-composition AFTER building all tweens: `window.__timelines["scene-id"] = tl;`.
- Place every tween at absolute seconds (`tl.fromTo(el, {...}, {...}, triggerSec)`) matching `transcript_cut.json` within `±2 frames` (`±0.067 s` at 30 fps).
- Never tween `display`, `visibility`, or `autoAlpha` directly on `.clip`; animate inner wrappers.
- Never copy full captions into cards — cards distill structure (keywords, numbers, contrasts, flows).
