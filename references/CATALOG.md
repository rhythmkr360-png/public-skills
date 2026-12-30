# Public upstream catalog

Start with the job you want to do. The entries below are links to the maintainers' repositories, not copies, endorsements, or instructions to install anything. The catalog itself needs no plugins or account configuration.

| If you want to… | Start here | What to look for |
| --- | --- | --- |
| Improve a layout that looks like a placeholder | [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Pick one layout, type, or spacing issue and compare a before/after at phone width. |
| Stage interactive motion in a browser | [GSAP Skills](https://github.com/greensock/gsap-skills) | Choose a timeline or scroll pattern and give it a reduced-motion alternative. |
| Animate a mathematical idea | [Manim skills](https://github.com/adithya-s-k/manim_skill) | Start with the single relationship the animation needs to explain. |
| Cut a vertical video | [Vertical Video Editing Skills](https://github.com/nopefallacy/vertical-video-editing-skills) | Use its editing references for beat order, framing, and caption timing. |
| Plan a game mechanic | [Game Design Agent Skills](https://github.com/qiuaoru-coder/game-design-agent-skills) | Write the player's choice, the tradeoff, and a small playtest before building the full system. |
| Test copy instead of guessing | [Marketing Skills](https://github.com/coreyhaines31/marketingskills) | Choose customer research for an unknown audience, copy editing for an existing page, or A/B testing for a measurable change. |

## Design, development, and agent references

| Public source | Useful for | Upstream terms to check |
| --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Design direction and frontend critique | MIT |
| [Awesome Android UI](https://github.com/wasabeef/awesome-android-ui) | Finding native Android controls and interaction examples | MIT on the index; each library has its own terms |
| [Awesome Flutter](https://github.com/Solido/awesome-flutter) | Finding Flutter components and examples by category | The README dedicates the list under CC0; linked packages are separate |
| [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code) | Discovering tools, extensions, and workflows | [CC BY-NC-ND 4.0 on the list](https://github.com/hesreallyhim/awesome-claude-code/blob/main/LICENSE); linked projects are separate |
| [Anthropic Skills](https://github.com/anthropics/skills) | Studying how a skill is structured and keeping a task narrowly scoped | Check the individual skill and its bundled assets |
| [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | Web application and interface review workflows | README identifies MIT; check bundled components as well |
| [GameDev Skills](https://github.com/bindaksu/gamedev-skills) | Development patterns for gameplay prototypes | MIT |
| [Game Design Agent Skills](https://github.com/qiuaoru-coder/game-design-agent-skills) | Mechanics and systems design | MIT |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills) | Research, messaging, copy review, and experiments | MIT |
| [Vertical Video Editing Skills](https://github.com/nopefallacy/vertical-video-editing-skills) | Short-form edit decisions | MIT |
| [Instagram Agent](https://github.com/nategoldai/instagram-agent) | Social publishing workflow ideas, including Reels | MIT; reading the reference does not connect an account |

## Animation and video, by output

These are different approaches to a job, not dependencies that all have to be loaded together.

| Output | Upstream references and license indicators |
| --- | --- |
| Browser motion and 3D scenes | [GSAP Skills](https://github.com/greensock/gsap-skills) (timelines, MIT); [Open 3D Skills](https://github.com/Moh4696/open-3d-skills) (Three.js scenes, MIT); [Motion2Code](https://github.com/lovisdotio/motion2code) (recreate flat motion in code, MIT). |
| Motion briefs and title sequences | [Motion design agent skills](https://github.com/frankxai/awesome-motion-design-agent-skills) (direction and review, CC0-1.0); [Motion Graphics Skills](https://github.com/charlie947/motion-graphics-skills) (titles and charts, MIT); [Motion Skills](https://github.com/iart-ai/motion-skills) (graphic inserts and lower thirds, MIT). |
| Product and explainer videos | [Video Shotcraft](https://github.com/Vincentwei1021/video-shotcraft) (plan shots from a product page, Apache-2.0); [Explainer Video](https://github.com/doorlessai/explainer-video) (choose an explanatory visual style, MIT); [PPT Animation Skill](https://github.com/i-smiling-buddha/ppt-animation-skill) (presentation graphics, MIT). |
| Mathematical or code-drawn sequences | [Manim skills](https://github.com/adithya-s-k/manim_skill) (mathematical diagrams, MIT); [Every Frame Is Code](https://github.com/kiselas/every-frame-is-code) (draw frames programmatically, MIT). |
| Illustrated stories and shorts | [Cartoon Shorts Kit](https://github.com/WinkLore/cartoon-shorts-kit) (flat cartoons, MIT); [Claude Animated Shorts](https://github.com/mromidev/claude-animated-shorts) (2D characters in 3D scenes, MIT); [Shorts Studio Skills](https://github.com/fahniazz/shorts-studio-skills) (shorts and synchronized captions, MIT); [Claude Animation Skills](https://github.com/artemnovitckii/claude-animation-skills) (illustration styles, MIT). |
| Cinematic motion and editing | [Motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) (motion-led film direction, Apache-2.0); [Bang Motion](https://github.com/bangtutorial/bang-motion) (cinematic sequences, MIT); [Motion Master](https://github.com/WEBTROS/motion-master-video-editing-skill) (video editing workflow, MIT). |
| Rendering video in code | [Remotion Skills](https://github.com/remotion-dev/skills) (upstream [Remotion License](https://github.com/remotion-dev/skills/blob/main/LICENSE.md), not MIT); [Claude Remotion Skill](https://github.com/haidrrrry/claude-remotion-skill) (third-party guidance, MIT; it does not relicense Remotion). |

## Verifying a source before reuse

1. Open the upstream page. Check the maintainer, the exact revision and the license of the file or subdirectory you want. Public visibility is not a reuse license.
2. Distinguish the guide from the tool it describes and from any linked examples, recordings, fonts, screenshots, or other media. A repository's license indicator is not a blanket license for those materials.
3. If you vendor files, pin a full commit, keep the relevant license and notices, and record which files changed. If the terms are missing, different, or unclear, keep a link rather than bundling the material.
4. Read scripts and permissions before deciding to run anything. Availability and license identification are not a security or compatibility audit.

The repositories above were checked as public on GitHub. The following immutable source checkpoints also resolved; use them to compare a specific revision to its current upstream, not as a claim that it is the latest.

- [Marketing Skills checkpoint](https://github.com/coreyhaines31/marketingskills/tree/e85f3cbc2e4a79bf33b2a12e9bdd9087d414735b)
- [GameDev Skills checkpoint](https://github.com/bindaksu/gamedev-skills/tree/1fc844644ce26a40f0269a8bd3efe326e554bb7c)
- [Game Design Agent Skills checkpoint](https://github.com/qiuaoru-coder/game-design-agent-skills/tree/29e8c759ca26c6bd4f337744b647dc728bf322b6)
- [Vertical Video Editing Skills checkpoint](https://github.com/nopefallacy/vertical-video-editing-skills/tree/8de3a875a7856dba658027a8f64a6bdfe9800b9e)
- [Instagram Agent checkpoint](https://github.com/nategoldai/instagram-agent/tree/acd7615e7ad906809cd65284d70319dd7fe4dfac)
