![Draftpunk. A field kit for technical writing.](docs/banner.svg)

# Draftpunk

Give your AI a topic. Get a Markdown article you can open offline, with the cover, screenshots and diagrams right beside it.

A useful setup guide answers three questions. Which file do I edit? What should I see? How do I know it worked? Draftpunk asks the assistant to show each step, cite its sources and give you a way to test the result.

**[Try it in chat](#try-it-in-chat)** · **[Install](#install)** · **[Two complete demos](#two-complete-demos)** · **[Download the skill ZIP](https://github.com/titanxdevz/draftpunk/releases/download/v1.1.0/draftpunk.zip)**

## Try it in chat

Paste this into your AI assistant and swap in your topic.

```text
Write a hands-on guide to self-hosting OpenClaw on an Ubuntu VPS.
Use Draftpunk's instructions at
https://github.com/titanxdevz/draftpunk/blob/main/skills/draftpunk/SKILL.md

Check the official docs and show how to verify the result.
Include a cover, real screenshots with sources and an original diagram.
If you can't generate images, ask which tool I'd like to use and give me
a ready-to-copy prompt. If you can create files, bundle the post as a ZIP.
```

If your assistant can't open the link, paste [the instructions](skills/draftpunk/SKILL.md) into the chat or attach the extracted skill folder. In a text-only chat, you'll get Markdown and image prompts to save yourself. Browsing, screenshots, image generation and file delivery depend on the tools your assistant has.

## Install

Find [Draftpunk on skills.sh](https://skills.sh/titanxdevz/draftpunk/draftpunk) or run this from your project folder with Node.js and Git installed.

```sh
npx skills add titanxdevz/draftpunk --skill draftpunk
```

Pick your agent and installation scope when prompted. For a specific agent, append `-a claude-code`, `-a codex` or `-a cursor`. Add `-g` for a user-wide install. See the [skills CLI](https://github.com/vercel-labs/skills) for supported hosts.

Prefer a manual install? Download [draftpunk.zip](https://github.com/titanxdevz/draftpunk/releases/download/v1.1.0/draftpunk.zip) and extract the `draftpunk` folder into your agent's skills directory. You should see `SKILL.md`, `references/` and `scripts/` inside it.

Start a fresh conversation. In Codex, try this prompt.

```text
$draftpunk Explain how to set up Geyser and Floodgate
on one Paper server. Write for someone who already has Java players.
Show exactly what changes for a friend joining from a phone.
```

Other hosts may use `/draftpunk` or plain language. If you're upgrading from v1.0, install the new skill and update your saved prompts to use `draftpunk`.

## Two complete demos

| [Minecraft crossplay](examples/geyser-floodgate/blog.md) | [OpenClaw on Ubuntu](examples/openclaw-ubuntu/blog.md) |
| --- | --- |
| [![Minecraft crossplay cover](examples/geyser-floodgate/images/cover.png)](examples/geyser-floodgate/blog.md) | [![OpenClaw on Ubuntu cover](examples/openclaw-ubuntu/images/cover.png)](examples/openclaw-ubuntu/blog.md) |
| One Paper server, two editions. Includes plugin selection, ports and a crossplay test. | One VPS, a private dashboard and an SSH tunnel. Includes browser pairing and a logout test. |
| [Read the post](examples/geyser-floodgate/blog.md) · [ZIP with 7 images](https://github.com/titanxdevz/draftpunk/releases/download/v1.0.0/geyser-floodgate.zip) | [Read the post](examples/openclaw-ubuntu/blog.md) · [ZIP with 8 images](https://github.com/titanxdevz/draftpunk/releases/download/v1.0.0/openclaw-ubuntu.zip) |

### Where a screenshot earns its place

Paper users have a good reason to hesitate when the download says *Spigot*. The [GeyserMC setup page](https://geysermc.org/wiki/geyser/setup/) puts both names on the same tab. That's the moment to show the screen.

<img src="examples/geyser-floodgate/images/screenshot-paper.png" width="640" alt="GeyserMC groups Paper and Spigot on the same setup tab.">

### When a diagram works better

OpenClaw's dashboard uses the same loopback address on two machines. A screenshot of a URL leaves out the machine it belongs to. This diagram follows the connection.

<img src="examples/openclaw-ubuntu/images/private-gateway.svg" width="560" alt="The browser on the laptop reaches a loopback-only Gateway on the VPS through SSH.">

Both examples include original covers and captures of public sources. The OpenClaw product screen comes from its official demo. The live Minecraft join and Ubuntu deployment steps haven't been tested here. Check the linked compatibility pages before using version-specific settings.

## What if my AI can't make images?

Draftpunk asks which tool you'd like to use and gives you a prompt you can paste elsewhere. It includes the exact headline, composition, dimensions, filename and placement. Bring the image back to finish the article, or keep the prompts in a separate file.

An illustration can be generated. A screenshot has to come from a real screen. When the assistant can't capture one, it should explain what's missing and link the source. [Read the image handoff](skills/draftpunk/references/image-handoff.md).

## Check a post locally

The helper runs on Python 3.9+ with the standard library. Your AI handles the writing and research. From a clone of this repo, try these commands.

```sh
python skills/draftpunk/scripts/blog.py find tutorial
python skills/draftpunk/scripts/blog.py check examples/openclaw-ubuntu/blog.md
python skills/draftpunk/scripts/blog.py pack examples/openclaw-ubuntu/blog.md demo.zip
```

Open `demo.zip` and you'll find `blog.md` and `images/`. The packer checks cover placement, alt text and local paths, then extracts the archive and compares files byte for byte. It refuses to overwrite a ZIP. For a prompt handoff, put `image-prompts.md` beside the post and append `--prompt-only` to the pack command.

Use inline Markdown links like `![Flow](images/flow.svg)`. The helper doesn't check facts, verify screenshot provenance or handle every CMS syntax. Review the post before publishing.

## Under the hood

- [Writing playbook](skills/draftpunk/references/playbook.md) — how to structure tutorials, migrations, incident reports and benchmarks.
- [Editorial study](skills/draftpunk/references/study.md) — notes on 35 posts from Discord, Cloudflare, GitHub, Vercel and Stripe.
- [Dataset](skills/draftpunk/references/posts.jsonl) — source links, structure, image placement and editorial annotations.
- [Tests](tests/test_skill.py) — run `python -m unittest discover -s tests -v` from the repository root.

Found a broken step? [Open an issue](https://github.com/titanxdevz/draftpunk/issues) with the agent, the prompt and what happened. Please strip out tokens, private URLs and customer data first.
