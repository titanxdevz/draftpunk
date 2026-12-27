# Visual production for every full blog

## Cover

Use the available image generator automatically. Write an original art brief for this post. The default resembles a minimalist Vercel engineering cover. Match the article language and keep product spelling exact. Use the following composition as a starting point.

> Wide landscape, approximately 1.91:1. Full-bleed black, generous margins. Left half, two or three lines of large white modern sans-serif type with tight kerning, vertically centered. Render only the exact supplied headline. Right half, a single carefully lit object or technical construction showing the article’s central idea, with dark materials, fine edges and one purposeful accent color. A restrained grid can fade into the background. Keep the subject clear at thumbnail size. No publisher marks, extra lettering, watermarks or simulated UI.

Use a shorter accurate display title when the H1 is long. Choose a specific motif each time. An Ubuntu hosting post might pair a server stack with a red robotic lobster. A queueing post might show ordered packets entering a narrow gate. A database migration could show two data volumes connected by a single moving stream. Avoid repeating a generic server across topics.

Inspect spelling, line breaks, legibility, aspect ratio and safe margins. Regenerate incorrect text or use a text-free original visual with precise typesetting. If generation is unavailable, follow [the image handoff](image-handoff.md) first. Compose an SVG cover only if the user selects that option. Keep the entire image local and self-contained. Name the asset `images/cover.png`, `cover.webp`, `cover.jpg` or `cover.svg` and link it directly below the H1. Keep social metadata consistent.

## Real evidence

- Verify the publisher’s site and follow the project’s own link to GitHub. Match owner, repository and version. Link the canonical repository in prose. Add relevant release notes, pinned source lines or a verified working example where useful. Avoid unrelated repositories and forks. A non-GitHub project can use its official source host instead. Explain omissions briefly in the delivery note.
- Capture the actual page or authorized application using a browser screenshot tool. For GitHub, frame the owner and name plus the relevant README, release or code. Link the image to its source, e.g. `[![Repository owner and release tag](images/screenshot-release.png)](https://github.com/OWNER/REPO/releases/tag/TAG)` with real values. Use descriptive adjacent links as well.
- Prefer real product screens at decision points. For installation tutorials, aim for the repository, one setup choice and the resulting screen when accessible. For CLI articles, use real safe terminal output plus copyable commands. For research or conceptual posts, use the original figure source or relevant code when it adds evidence. Skip repetitive filler.
- Capture only shareable content. Avoid personal accounts, credentials, tokens, customer data and unrelated tabs. Frame the area cleanly, wait for fonts and lazy content, remove obstructing popups through ordinary UI controls and inspect the capture. Prefer PNG and short filenames such as `images/screenshot-setup.png`. Keep relevant labels readable on a phone.
- For third-party material check reuse terms, keep attribution, and record the source link and any required license or modification notice in the caption. For authorized local runs state what was tested and the version. Distinguish an official demo or documentation capture from a live installation. If a UI is unavailable, use a verified public demo or relevant docs. If no suitable capture can be included, link the source and use a clearly labeled original diagram. Never synthesize evidence or pass generated UI off as a screenshot.

## Diagrams and final review

Create at least one useful diagram by default. Choose a numbered sequence for timing, a boundary map for infrastructure, a decision tree for troubleshooting, or a measured plot for performance. Keep names, ports, states and units consistent across code, figures and captions. Use `images/diagram-<subject>.svg` for self-contained originals. For simple state traces use the `figure` command in [the playbook](playbook.md). Use custom SVG for branches and networks. Inspect the rendered output for clipping and contrast.

Introduce each visual with the question it answers. Give meaningful alt text and a caption explaining the takeaway. Link sources right there. Avoid galleries disconnected from the text.

The packer checks local references and the first cover by default. Its warnings about GitHub, raster captures and SVG figures are only prompts for review. Inspect provenance and content manually. Use `--no-cover` for an explicit opt-out or `--prompt-only` for a requested handoff. Keep captures, credentials, private notes, scripts and scratch files outside the deliverable unless intentionally used as public illustrations. Check that the ZIP opens with `blog.md` and `images/` at its root.
