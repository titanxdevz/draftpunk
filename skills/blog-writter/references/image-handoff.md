# When the assistant cannot create images

Ask which image tool the reader prefers or whether they want a copyable prompt. Ask once for the whole post. If they already specified a preference, follow it. Provide a useful prompt immediately, even when the conversation cannot pause for an answer.

**Connected tool** — If selected and available, generate the image, inspect it, save it locally and embed it. When the selected generator is not connected, adapt the prompt for that tool and let the reader provide the result. Keep sensitive content out of prompts.

**Prompt only** — Supply the full brief as plain text in chat. If files are supported, put a copy in `image-prompts.md` beside `blog.md`. For each illustration, specify the filename, exact text and line breaks, intended dimensions, composition, subject, exclusions, suggested alt text and placement. Write actual prompts tailored to the topic. Include no unresolved template variables. Use this example as a model.

> Create a 1920 × 1008 landscape editorial cover. Pure black background. On the left, set a bold white sans-serif headline on two lines, “When the queue” and “backs up”. On the right, show a single-file line of translucent blue glass cubes stopped at a narrow brushed-steel gate. One cube has passed through. Leave generous outer margins. Keep contrast high at phone size. No additional words, labels, logos, people or UI.

Save the example result as `images/cover.png`. Suggested alt text is “A line of glass cubes waits at a gate that passes one at a time.” Place it immediately below the H1. For generators that struggle with text, provide a text-free variant with space on the left and give the title separately.

Use an original diagram if possible. For a user-selected prompt handoff, package the available files with `python "<skill>/scripts/blog.py" pack blog.md handoff.zip --prompt-only`. Identify this as a prompt bundle and state which images are pending. If the user later provides a cover, verify and embed it, then run the standard pack command with a new filename. The finished article ZIP omits the prompts.

**No files available** — Give the Markdown, prompts and any original SVG in separate labeled blocks. A user can save these directly. Never turn a prompt into an alleged screenshot. A screenshot requires an authentic capture or a supplied source.
