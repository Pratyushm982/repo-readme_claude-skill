# README style guide

## Length
About 100 to 220 lines. The aim is that a stranger understands the project and can run it. If a section grows past a screen, move the detail to `docs/` and link it.

## Voice
Plain, direct, present tense. Describe what the thing does, not how impressive it is. Avoid "powerful", "seamless", "cutting-edge". Write for someone who has never seen the project.

## Header
- Order: title, tagline, badges, nav, images. Nothing sits above the title.
- Tagline: one sentence, with at most two links to the key technology or hardware.
- Badges: 2 to 5, all static facts read from the project (language version, main framework, platform, license). No test, build or CI badges: they go red for reasons unrelated to the project and tell a visitor little.
- Nav: one link per section that exists, no more.
- Images: one or two in the whole README, under the nav, the most striking first. One image: `width="640"`; two: `width="49%"` each. More figures belong in `docs/`.

## Summary
2 to 4 sentences. What it is, who it is for, why it exists. Do not repeat the feature list.

## Key Features
5 to 8 bullets, each starting with a bold phrase. User-visible abilities, not implementation chores. Numbers only if the project's own files or the user support them.

## How To Use
Prerequisites, then clone, install, run in one block. Mention the OS-specific line where it differs. Add a small table for controls, options or keys only if a user needs it to get started.

## Project Structure
An annotated tree of what matters, usually 10 to 30 lines. Skip caches, virtual environments, build output and git-ignored files.

## Never include
- Emails, phone numbers, local paths such as `C:\Users\...`, keys or tokens
- Private material: reports, slides, notes, assistant or tool configuration
- Internal history ("we validated this against...", "ported from my old version")
- Footers, "support me" or donation sections unless asked
- Claims you could not verify. Say less instead.
