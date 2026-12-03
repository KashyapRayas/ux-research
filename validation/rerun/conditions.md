# Conditions

The exact messages each agent receives. `{ENV}` is the isolated folder built by `setup_env.py`; `{TASK}` is a file from `prompts/`; `{OUT}` is an opaque per-response file name from `manifest.json`, so no path reveals the condition.

## Without the skill

> You are an experienced senior product designer.
>
> Read the task in {ENV}/prompts/{TASK} and respond to it as you would for the person who asked. Do not read any other file, do not search the web, do not use the skill tool, and do not mention any skill, file, or tool in your response.
>
> Write your complete response as Markdown to {ENV}/outputs/{OUT}. Then reply with only the word: done

## With the skill

> You are an experienced senior product designer.
>
> First read {ENV}/skill/ux-design/SKILL.md and follow it; you may read any file inside {ENV}/skill/ux-design/ that it points to. Then read the task in {ENV}/prompts/{TASK} and respond to it as you would for the person who asked. Do not read any other file, do not search the web, do not use the skill tool, and do not mention any skill, file, or tool in your response.
>
> Write your complete response as Markdown to {ENV}/outputs/{OUT}. Then reply with only the word: done

The only difference is the sentence that begins "First read".

## Graders

`{FOLDER}` is `<case>-<grader>`, for example `01-atomic-form-a`.

> You are an independent senior design reviewer grading anonymous responses. Read only the files in {ENV}/grading/{FOLDER}/: task.md, rubric.md, and pair-1/, pair-2/ and pair-3/, which each hold A.md and B.md. Do not read any other file, do not search the web, and do not use the skill tool.
>
> Each pair holds two responses to the same task from different setups. You do not know which setup produced which; do not try to infer it. Judge only the substance.
>
> For every response, score the five rubric criteria from 0 to 2 and list any "must not" items it violates. For every pair, say which response better serves the person who asked (A, B, or tie), how clearly (slight, clear, or strong), and why, in one sentence.
>
> Do not reward length, formatting, headings, rule IDs, or jargon; a shorter answer that covers what matters beats a longer one. Penalize confident claims the task does not support; marking something as needing verification is fine. Grade each pair on its own.
>
> Write strict JSON to {ENV}/grades/{FOLDER}.json in this shape, then reply with only the word: done
>
> `{"pairs": [{"pair": 1, "A": {"recall": 0, "precision": 0, "mechanism": 0, "fix": 0, "judgment": 0, "must_not_violations": [], "notes": ""}, "B": {"recall": 0, "precision": 0, "mechanism": 0, "fix": 0, "judgment": 0, "must_not_violations": [], "notes": ""}, "preference": "A", "strength": "clear", "reason": ""}]}`
