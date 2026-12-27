# How five developer blogs pair writing and images

Snapshot of 35 English posts, seven per publisher, selected from visible listings for breadth of topic and format. This is a purposive sample, not a traffic ranking or a complete archive. Stripe adds API evolution and database work to the four requested publications. Each ID points to one line in [posts.jsonl](posts.jsonl). Observations describe this sample only.

|Publisher|Median word proxy|Median H2|Posts with preformatted blocks|Posts with body images¹|Median words before first image¹|Raw body image hints|
|---|---:|---:|---:|---:|---:|---|
|[Discord](https://discord.com/blog/)|1,154|5|2/7|6/7|241|35 PNG, 7 GIF, 2 JPEG|
|[Cloudflare](https://blog.cloudflare.com/)|2,191|5|4/7|7/7|656|33 WebP requests|
|[GitHub](https://github.blog/)|1,896|5|5/7|2/7|417²|4 PNG|
|[Vercel](https://vercel.com/blog)|1,817|5|5/7|5/7|140|10 PNG, 5 WebP|
|[Stripe](https://stripe.dev/blog/topic/engineering)|1,886|3|3/7|7/7|315|26 PNG, 11 SVG, 3 GIF, 3 JPEG|

¹ Excludes five instances of a verified 1600 × 15 Discord divider. Medians use only illustrated posts. Format totals include all 139 retained image tags, including dividers and possible variants. ² Rounded to nearest whole word, half up. Placement describes evidence, not a target.

## Editorial decisions behind the numbers

**Discord** uses the reader's experience to make a system problem tangible. [D1](https://discord.com/blog/how-discord-sheds-the-right-traffic-when-things-go-wrong) puts the reader on call. After about 275 words the reader sees the blunt control. Motion follows almost immediately to explain its effect. [D3](https://discord.com/blog/modernizing-the-video-playback-experience-at-discord) combines stills, motion and a concluding comparison. The timing of a playhead benefits from motion. A line-count comparison would be more accessible as a real table. D7's only retained image is a divider. Reserve illustration for changes readers need to see.

**Cloudflare** often defines the measurement or system before drawing it. [C5](https://blog.cloudflare.com/crawler-waste-freshness/) starts with a familiar repeat fetch, defines waste and reaches its first plotted comparison around word 1,085. [C1](https://blog.cloudflare.com/global-rate-limiting/) uses multiple schematics to explain coordination. C2 moves from dependencies to effects. The CDN requests WebP even when the embedded source filename says PNG. Distinguish authoring format from delivery.

**GitHub** turns a workflow into a sequence readers can repeat. [G5](https://github.blog/ai-and-ml/github-copilot/how-to-use-evals-to-make-github-copilot-more-effective/) has 13 preformatted blocks and no retained body image. [G1](https://github.blog/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) has one wide pipeline graphic. G6 pairs cost with quality. Put the illustration where a relationship is harder to infer from code. Split very wide pipelines on mobile.

**Vercel** varies image placement with the promise. [V1](https://vercel.com/blog/how-we-built-vercel-racing-club) shows the experience before prose. [V2](https://vercel.com/blog/patching-the-linux-kernel-for-99-faster-build-cache-initialization) saves the patch correspondence until the resolution, around word 1,729. Four related image elements there should not be read as four editorial beats. Interactive pages can tell a visual story even with zero conventional images.

**Stripe** builds an evolving mental model. [T1](https://stripe.dev/blog/database-mirroring-how-stripe-tests-database-changes-with-production-traffic) moves from an overview to a timeline to more detailed request paths. [T7](https://stripe.dev/blog/payment-api-design) mixes historical material and vector diagrams across a long API history. T2 compares workflows before showing motion. Repeated shapes and labels let readers spot the one component that changed.

## Social cards and body figures

Two share assets per publisher were visually sampled, IDs ending in 1 and 4. All ten were PNG. Discord used a wide character composition with no article headline, GitHub used pixel illustrations at 16:9, Cloudflare paired a left-aligned title with an orange object, Vercel used light type on black with product imagery or a symbol, and Stripe used a pale typographic grid with abstract line work. The latter three were near 1.91:1. These are social metadata assets. Their presence does not prove a visible hero. The transferable choice is between recognition through illustration and clarity through a title card. Design an independent visual identity.

## Dataset and limits

Each UTF-8 JSON line has id, publisher, url, title, share_image and sometimes share_png_observed. Type, opening, structure and visual_advice are human-readable editorial annotations for retrieval. Advice is a recommendation. Counts are extracted from static HTML, using Discord .article_text-wr, Cloudflare .article-content, GitHub .markdown-body, Vercel article and Stripe's articleBody class. words_proxy counts whitespace tokens in paragraphs, list items and preformatted blocks without nested list duplication. Headings, captions and custom components may be omitted. h2, h3, pre, tables and videos are tag counts.

Each images entry records src, approximate after_words, nearest section, alt_present, HTML width and height when available, and format_hint from URL suffix or WebP transformation. Data placeholders and declared widths below 60 pixels were filtered. decorative and possible_variant_group are optional review flags. Body thumbnails were spot-checked at first and last positions where retrievable. MIME types and rendering were not verified for every asset. Missing tags do not rule out CSS backgrounds, inline SVG, embeds or client-side charts. Links may change. No source artwork or article bodies are bundled.
