# Closed Caption Subtitles

This repository contains a practical, implementation-ready guidance resource for creating, delivering and governing Closed Caption Subtitles (CCS) across audiovisual production and digital media workflows.

The documents here are designed to support accessibility, editorial quality, technical delivery and AI-assisted production governance. They are especially useful when teams are creating captions for video, streaming, live content, interactive media and game-related audiovisual experiences.

## What this repository includes

- `Closed_Caption_Subtitle_Guidelines.md` — the main policy and technical guidance document
- `AGENTS.md` — repository instructions for AI-assisted work and governance expectations
- `LICENSE` — repository licence terms
- `README.md` — an entry point for understanding the project and using it in workflows

## Find captioning rules and production checks

This is a navigation view of the [canonical guidelines](Closed_Caption_Subtitle_Guidelines.md), not a second rule set. Use the linked sections for the full wording, individual CCS identifiers, normative strength, exceptions, audience and delivery-profile qualifications. The evidence routes below point to the guideline's existing QA layers; they do not describe tests implemented in this repository or establish that a caption track passes.

| Rule group (original identifiers) | What to find | Evidence route |
| --- | --- | --- |
| [CCS 001–006](Closed_Caption_Subtitle_Guidelines.md#4-editorial-accuracy-and-fidelity) | Complete, faithful access to meaningful audio, including names and relevant on-screen text | Human review against final picture and audio |
| [CCS 007–010](Closed_Caption_Subtitle_Guidelines.md#5-caption-structure-and-line-breaks) | Linguistic units, line count, rendered width and authored breaks | Editorial review and rendered playback |
| [CCS 011–015](Closed_Caption_Subtitle_Guidelines.md#6-timing-and-synchronisation) | Reading profile, speech sync, cuts, gaps and interruption | Timed playback and profile-specific metrics |
| [CCS 016–018](Closed_Caption_Subtitle_Guidelines.md#7-speaker-identification) | Recognisable speakers without colour alone; speaker metadata | Editorial review and rendered playback |
| [CCS 019–023](Closed_Caption_Subtitle_Guidelines.md#8-sound-effects-music-and-speech-characteristics) | Meaningful sounds, music, relevant lyrics, speech characteristics and uncertainty | Human review against final soundtrack |
| [CCS 024–027](Closed_Caption_Subtitle_Guidelines.md#9-visual-presentation-and-positioning) | Readable defaults, contrast, scalable sizing and unobstructed picture information | Device and viewport testing |
| [CCS 028–030](Closed_Caption_Subtitle_Guidelines.md#10-live-closed-caption-subtitles) | Live preparation, accuracy and latency, and review of recordings | Live monitoring and separate prerecorded review |
| [CCS 031–033](Closed_Caption_Subtitle_Guidelines.md#12-technical-formats-and-delivery) | Delivery profile, preservation of semantics and technical data, syntax and rendering | File validation and end-to-end comparison |

The numbered rules are not the entire guidance. Also consult:

| Production question | Source section |
| --- | --- |
| Who prepares, reviews and delivers the track? | [Roles and workflow](Closed_Caption_Subtitle_Guidelines.md#3-roles-and-workflow) |
| Which audience-specific profile applies? | [Children and other audience contexts](Closed_Caption_Subtitle_Guidelines.md#11-children-and-other-audience-contexts) |
| Can a viewer find, activate and configure captions? | [Accessible media player requirements](Closed_Caption_Subtitle_Guidelines.md#13-accessible-media-player-requirements) |
| What evidence is needed for acceptance? | [QA layers and minimum acceptance criteria](Closed_Caption_Subtitle_Guidelines.md#14-quality-assurance-and-acceptance-tests) |
| What can AI assist with, and what needs human review? | [AI-assisted production governance](Closed_Caption_Subtitle_Guidelines.md#15-ai-assisted-production-governance) |
| What happens when a requirement cannot be met or an asset changes? | [Exceptions and change control](Closed_Caption_Subtitle_Guidelines.md#16-exceptions-and-change-control) |

For handoffs, use the [production workflow and handoff map](Production_Workflow_and_Handoff_Map.md). For AI-assisted retrieval, use the [RAG and activity prompts](Closed-Caption-Subtitles-RAGs-and-Prompts/README.md) and [agent guidance](AGENTS.md). The RAG reference is an earlier pinned source snapshot; resolve current rule wording against the canonical guideline. Retrieve that wording rather than treating this index or the snapshot as a new authority. A syntactically valid file, an accuracy score or an AI-generated review is not proof of audience access, compliance or human approval.

## Purpose

The repository defines how to create and maintain CCS that are:

- accurate and faithful to the spoken content and meaningful audio
- synchronised with the media asset
- readable and usable in real viewing conditions
- deliverable across the intended platform or player environment
- governed correctly when AI is involved in caption generation or review

This is not just a transcription guide. It is a production and accessibility framework covering editorial choices, technical delivery, player controls, QA and AI-assisted authoring.

## Core principles

The guidance in this repository is grounded in a few essential principles:

- Caption essential speech and meaningful sound, not just obvious dialogue
- Preserve meaning, timing and speaker intent
- Treat captions as accessibility content, not an afterthought
- Keep captions synchronised with the actual media and player experience
- Design for real viewers, not just a perfect transcript
- Use AI as an assistive tool, not as an unreviewed approval system
- Retain human review wherever meaning, judgment or final publication decisions matter

## Why this matters in AI-managed production workflows

Modern media and game production pipelines often rely on AI for:

- transcription and diarisation
- automated cue creation and timing suggestions
- speaker identification and sound detection
- term and glossary checks
- format conversion and validation
- QA triage and workflow automation

This repository helps teams use those tools responsibly. It makes a clear distinction between what AI can assist with and what requires human editorial review, technical validation and final approval.

In practice, AI should speed up the process without weakening caption quality. The guidance here requires that machine-generated outputs still undergo editorial review, correctness checks, and platform-level validation before publication.

## How this fits video production

This repository is directly relevant to:

- broadcast and streaming video
- short-form video and social media content
- live event captioning
- prerecorded media archive and repackaging
- platform delivery across web, app and device ecosystems

Typical uses include:

- creating caption tracks for a finished video
- reviewing AI-generated subtitles before publishing
- validating WebVTT, TTML/IMSC or EBU-TT outputs
- checking timing, line breaks, speaker labelling and meaningful sound coverage
- documenting quality control and exceptions

## How this fits game production and interactive media

This repository is also highly relevant to game production, especially where audiovisual content and in-game access features overlap.

In games and interactive media, captions can be used for:

- dialogue and character speech
- narrative scenes and cutscenes
- menus and interface communication
- sound events and gameplay cues
- cinematic sequences and tutorials
- live or recorded streams and community content
- accessibility settings and player-controlled text presentation

In an AI-managed game production workflow, the resource can help teams:

- define caption requirements during pre-production
- generate draft subtitle timing from voice or script data
- review sound, speaker and warning cues for accessibility
- validate game menu and cinematic caption rendering across devices
- ensure caption controls are discoverable and operable in the player experience
- maintain a traceable decision record for exceptions or risk-based compromises

## Recommended workflow for AI-assisted captioning

A sound production workflow using this repository might look like this:

1. Confirm media version, language, platform and delivery profile
2. Gather the final audio, scripts and contextual glossary
3. Use AI to help generate draft transcripts, sound tags and timing suggestions
4. Review the output for accuracy, meaning, sound coverage and speaker clarity
5. Correct timing, speaker labels and readability issues
6. Validate the file against the target format/profile and delivery requirements
7. Test the rendered caption in representative players and devices
8. Record decisions, issues and final approval status

## AI governance expectations

This repository makes the boundaries of acceptable AI assistance explicit:

- AI may support transcript generation, terminology checks and QA triage
- AI must not silently invent dialogue, sounds or speaker identities
- AI-generated captions must be reviewed before publication in prerecorded media
- human review remains mandatory where meaning or accessibility impact matters
- decisions and exceptions should be traceable and auditable

## Key file to read first

For production and implementation work, start with:

- `Closed_Caption_Subtitle_Guidelines.md`

For AI workflow governance and environment-specific instructions, also read:

- `AGENTS.md`

## Practical use cases

This repository can support teams working on:

- streaming platform accessibility
- video-on-demand publishing
- live event caption operations
- localisation and subtitle repurposing
- game cutscene and cinematic accessibility
- AI-assisted content pipelines and review tools
- internal quality and compliance processes

## Implementation summary

Use this repository as a reference for designing or reviewing a captioning service or workflow, including:

- editorial quality checks
- speaker and sound coverage requirements
- delivery format selection
- accessibility testing of player controls
- AI-assisted caption production governance
- exception handling and review records

## Repository status

This is a documentation and guidance repository for governance and production practice. It is intended to be used as a reference model for organisation-specific implementation, workflow design and AI-assisted media accessibility work.

## License

This project is released under the repository's `LICENSE` file. Please review that file before redistribution or adaptation.

## Summary

Closed Caption Subtitles is a practical repository for creating accessible and high-quality captioning systems across media and games. It provides both the production guidance and the AI governance model needed to ensure captioning remains accurate, usable and accountable in modern automated workflows.

## About the author

Gareth Ford Williams is a senior leader in accessibility and inclusive design and co-founder of Double FW Ltd. His work spans accessibility, UX, technical standards, assistive technology and inclusive media. At the BBC, he led accessibility and UX work and chaired standards governance, translating research and policy into practical guidance.

## About Double FW Ltd

Double FW Ltd is a UK accessibility and inclusive design consultancy. It helps organisations build accessibility into strategy, governance, brands, products, content and services. Its public repositories provide practical guidance for people and AI-assisted workflows.
