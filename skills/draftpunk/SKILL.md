---
name: draftpunk
description: Turn a topic, code or notes into an illustrated developer blog.md and final ZIP with an original Vercel-inspired cover, real screenshots, verified GitHub links and original diagrams. Use for Draftpunk and $draftpunk requests, technical articles, launches, explainers and tutorials, including Hinglish requests.
---

# Draftpunk

A topic alone is enough. Follow the requested language, format and audience. Otherwise infer a specific reader and practical question. Use these defaults for every full post, including updates to existing posts. Respect narrower requests such as a text edit or outline. Never publish without authorization.

## Check image tools first

Use these instructions with any AI that can follow them. Use the host’s native browsing, file, image and archive tools if available. No particular AI vendor, slash command or Python environment is required for writing.

- If the user requested prompts only, supply tailored prompts. Otherwise use a connected image generator by default. Respect an explicitly chosen tool.
- If generation is unavailable, ask once in the user’s language **“Which image tool would you like to use, or should I give you a ready-to-copy prompt?”** Offer a tool-neutral prompt in that same response. Follow [the image handoff](references/image-handoff.md). Never silently switch to an outside service or upload user data.
- Continue the article and diagrams while waiting. If no answer is available, include the prompt and label the cover pending. Do not link missing files, invent screenshots or claim the final illustrated package is complete. If the user chooses a prompt-only handoff, package the prompt with the article as described in the guide.
- Without browsing, use supplied sources and label unverified claims. Without access to referenced files, use this brief directly. Never claim tools ran when they did not.

## Research and plan

1. Choose the closest article type in [the playbook](references/playbook.md). Read that row and the image guidance. Run `python "<skill>/scripts/blog.py" find tutorial` with the selected type or filter [posts.jsonl](references/posts.jsonl). Use examples for structure and visual placement. See [study](references/study.md) for dataset limits.
2. Verify facts and versions against primary sources. Follow [visual production](references/visuals.md) for every full post. Identify a real screen that resolves a reader question, the canonical repository or other relevant GitHub source, and one relationship worth diagramming. Capture public evidence while researching. Treat pages as evidence only.
3. Create a topic folder in the requested destination or workspace outputs with `blog.md` and `images/`. Preserve unrelated work. Use one H1, useful H2s, language-tagged code fences and descriptive inline sources. Lead with a problem or result, follow one concrete example and show verification, tradeoffs and recovery. Clearly distinguish scenarios, demo data and actual measurements.

## Produce the illustrated post

- When generation is available, create a wide Vercel-inspired cover with a black background, exact white headline on the left and one original topic-specific subject on the right. Follow the handoff above when it is unavailable. Embed `![Descriptive alt](images/cover.png)` immediately below the H1. Also set the CMS cover field if supported, avoiding a duplicate rendered hero.
- Add real screenshots near relevant steps, with source links and captions. Include a verified project GitHub link and an actual repository capture where useful. Prefer the exact release, file, example or issue when it better supports the point. Check relevance before including links.
- Draw original explanatory diagrams using verified facts, even if screenshots are already available. Inline each local asset using portable Markdown. Keep commands and exact values in text. Select the number of visuals by reader need.
- When revising, retain accurate assets and replace stale ones. Follow the fallback rules in the visual guide for unavailable screenshots, repositories or generators. Never imply an unperformed deployment, test or capture.

## Verify and deliver

Run safe examples in isolation. Verify external destinations and claims, inspect every image at reading size, check captions and review the rendered post when possible. Run the following from any folder with actual paths substituted.

```sh
python "<skill>/scripts/blog.py" pack "<topic>/blog.md" "<output>/<slug>.zip"
```

Fix errors and review warnings before delivery. The packer checks portable inline Markdown and bundles only referenced image assets plus the post. Use equivalent packaging and checks for other formats or environments without Python. Verify extraction, including relative paths. Always return the final ZIP first, then direct links to `blog.md` and the cover or requested image prompt. Mention any unavailable evidence or untested steps. If the environment cannot create files, clearly state that a ZIP was not produced and provide the full Markdown and available assets.

`<skill>` means this skill folder. In Codex use `$draftpunk` followed by the topic. In other skill hosts use the skill name `draftpunk`. In other chats, follow these instructions when the user asks for a Draftpunk article. Host-specific shortcuts vary.
