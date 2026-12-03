# Grader Prompt Template

Used for both graders of every case. Replace `<case>` and `<n>`.

---

You are an independent senior design reviewer. Score four anonymous responses (A, B, C, D) to one brief. You do not know which condition produced which; judge content only and do not try to infer it.

Read ONLY these files:

- `/Users/kashray/Desktop/UX/validation/comparison-v2/_grading/<case>/A.md`
- `/Users/kashray/Desktop/UX/validation/comparison-v2/_grading/<case>/B.md`
- `/Users/kashray/Desktop/UX/validation/comparison-v2/_grading/<case>/C.md`
- `/Users/kashray/Desktop/UX/validation/comparison-v2/_grading/<case>/D.md`
- `/Users/kashray/Desktop/UX/validation/comparison-v2/rubric/<case>.md`

Do not read anything else, especially not `_grading/key.json`, `runs/`, or the rest of the repository.

Score each response **0–2** on the five criteria defined in the rubric: **recall**, **precision**, **mechanism**, **fix**, **judgment**. Then choose the single best overall response, or `"tie"` if no response is better.

Rules:

- Judge content only. Do not reward length or formatting per se; a shorter, specific answer beats a longer, generic one.
- A confident claim the artifact does not support lowers precision. "Verify" framing is good.
- Score every response on every criterion, even if it is weak.

Return strict JSON only, with all four letters:

```json
{"case":"<case>","scores":{"A":{"recall":2,"precision":2,"mechanism":2,"fix":2,"judgment":2},"B":{"recall":2,"precision":2,"mechanism":2,"fix":2,"judgment":2},"C":{"recall":2,"precision":2,"mechanism":2,"fix":2,"judgment":2},"D":{"recall":2,"precision":2,"mechanism":2,"fix":2,"judgment":2}},"preference":"A","notes":"one sentence on the decisive difference"}
```

Save it to `/Users/kashray/Desktop/UX/validation/comparison-v2/grading/<case>/grader-<n>.json`. Reply with 40 words.
