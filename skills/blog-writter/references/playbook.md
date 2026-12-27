# From topic to illustrated article

## Choose by the question a reader needs answered

Each row is a suggested argument, not a compulsory outline. IDs resolve through `blog.py find ID` or the dataset.

|Type and examples|Lead and development|Figure and placement|Finish|
|---|---|---|---|
|tutorial · G5 G3|Show a failing input or desired output. Set prerequisites, make the smallest change, run it, break one assumption.|After the first confusing step, show state before and after. Keep commands copyable.|Give expected output and recovery for a likely error.|
|architecture · D1 C1 T3|Walk one request until the simple design fails. Name the invariant. Introduce each component only when needed.|Just before tracing the new path, draw numbered arrows with an explicit failure branch. Repeat the same layout for the old path if needed.|Who pays the extra cost and when is the simpler design enough?|
|performance · V2 V6 T6|State workload and symptom. Show baseline, isolate a cause, change one variable, repeat.|Place matched bars by the comparison or a distribution next to tail behavior. Label units, range, sample size and environment.|Report regressions, variance and cost to reproduce.|
|incident · C2|Start with impact and scope. Separate observation, trigger, contributing conditions, mitigation and uncertainty.|Put a timezone-labeled timeline after impact. Add a dependency sketch only when propagation is unclear.|List verified fixes, remaining risks and how to detect recurrence.|
|launch · D4 V4 T2|Name who can do what now and availability. Walk the first successful use before internals.|Show the actual result early. Crop the control near the instructions. Use paired flows for fewer steps.|Link setup and spell out access limitations.|
|release · D2 D7 G2|Lead with the most consequential change. Group changes by reader task. Separate breaking changes.|Use a compatibility table for many versions or one visual for a changed interaction.|Give upgrade and rollback guidance where relevant.|
|migration · D3 T5|Inventory existing paths, define compatibility, explain staged replacement and cutover.|Compare the same state in both systems before rollout. Show adoption only with real counts.|What remains, and what triggers reversal?|
|research · C5 G6 V3|Lead with a bounded finding. Define the population, exclusions and denominator before interpretation.|One plot per disputed claim. Put the takeaway in its heading. Include a text or table equivalent.|Explain uncertainty, alternative explanations and reproducibility.|
|testing · T1 V5|Show how a superficially passing test misses a defect. Specify the oracle and isolation.|Pair expected and observed artifacts at the failure. Diagram shadow traffic if it could cause side effects.|Provide a regression test and what it cannot catch.|
|explainer · V7 T4|Start with a misconception. Follow one object across interfaces. Address the closest competing concept.|Expand one diagram at each new boundary. Use a table when readers need exact lookup.|Give a rule for choosing and one counterexample.|
|case-study · V1 T7|Open with the finished experience or early constraint. Reconstruct choices and rejected options from evidence.|Show the outcome, then a consistent sequence of design states next to their tradeoffs.|Identify the transferable lesson and its limits.|

## Write like the person who debugged it

- Replace a generic title such as “The ultimate guide to caching” with a concrete puzzle such as “Why the second request still hits the database”. Promise only what the post resolves.
- Carry one object through prose, figures and code. If the example starts with request 42, keep its ID, units and timestamps. At each boundary explain what changed and what stayed true.
- Let headings answer skim readers. “The lock covers only one process” is more useful than “Implementation details”. Use questions for competing definitions and verbs for sequential actions.
- Alternate an observation, its explanation and a consequence. Show the strongest alternative fairly. Use first person only for actions the author can substantiate. Quote output exactly and label simulated traces.
- Keep explanations close to code. Say what to inspect before a long block. Follow it with the result and what failure looks like. Omit ornamental summaries and generic introductions.

## Image production

Choose the job first. Social preview art earns a click. An inline figure resolves a question. A branded card rarely needs repeating in the body.

|Job|Asset choice|How to produce it|
|---|---|---|
|Preview or metaphor|Original illustration, PNG or WebP|For every full post follow [visual production](visuals.md) and start at 1200 × 630 with safe central margins. Request an original scene tied to the mechanism, a single focal point, uncluttered space for type and no logos. Add precise type separately. Check the platform crop.|
|Exact systems or data|SVG with selectable labels, PNG fallback|Draw from checked components or measurements. Give axes units, avoid misleading scales, distinguish states with text or shape as well as color. Recheck every arrow.|
|UI proof|PNG or lossless WebP|Capture authorized UI at high density. Mask private data. Keep enough surrounding UI to locate the action. Never generate evidence of a real screen.|
|Physical context|Licensed JPEG, WebP or AVIF|Choose a photograph only when the object or environment matters. Confirm the renderer supports the format.|
|Timing and transitions|Short controlled video or a sequence of stills|Use motion only if order or timing is the lesson. Prefer numbered stills for portable Markdown. Provide the result in text. Avoid autoplay dependence.|
|Exact values or code|Markdown table or fenced block|Never force retyping from a screenshot. Add a separate figure only if it teaches relationships.|

**Acquisition.** Prefer owned assets. For downloads open the original source, verify permission for the intended use and alterations, record creator, source URL, license link and modifications, then save the actual image locally. Check the file opens. Avoid remote tracking, hotlinks and untrusted active SVG content. Dataset URLs identify examples and grant no reuse rights. When licensing or tooling is unclear, create an original schematic. Label conceptual mockups.

**Placement.** Introduce the question immediately before the figure. Alt text should convey the essential relationship. Use a caption for the inference or limitation. Give complex figures a text equivalent. At phone width split crowded diagrams. Check dark backgrounds, contrast, clipping and file size. Avoid fixed image intervals.

**Local figure fallback.** For short state traces or comparisons run the following from the article folder, substituting the actual helper path. Use 2–6 rows. The final row gets emphasis. Keep labels under 13 characters and descriptions under two lines. Use unique filenames. Inspect long or wide glyphs.

```sh
python "<skill>/scripts/blog.py" figure images/trace.svg "One request through the cache" "Lookup|The key is missing." "Fetch|Read the record from storage." "Reuse|The next lookup returns the saved value."
```

For branching graphs or quantitative charts, draw the appropriate figure separately. A row list cannot express a network or a distribution.
