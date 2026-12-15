# Feedback on your new chunks and ground truth

**Overall**: a big step forward. The chunks fit the method, the hypotheses are short and clear, and with your ground truth we can finally check the model. The result: **the model mostly does not agree with you**. This is a useful result and a good topic for your presentation.

## What you did well

- **The chunks**: 72, 8 per story, all under 300 words and copied exactly from the book.
- **The rubric**: one question per dimension, 8 labels, one short sentence per hypothesis.
- **The ground truth**: 71 of 72 chunks annotated in both dimensions.

## The coded version: two notebooks

They follow your plan, with the chunks instead of the whole stories. They are already executed, and the scores are saved, so you can run them again in a few minutes.

- **`Zorzi_1_TFIDF_chunks_ES.ipynb`**: the 15 top lemmas of each story, from its 8 chunks joined together, compared with the whole stories.
- **`Zorzi_2_zero-shot_chunks_ES.ipynb`**: your 16 hypotheses on the 72 chunks, the validation, the disagreements, and the final table of your plan (`results/irobot_summary_chunks.csv`).

Your dimensions A and B replace *relationship*, *problem* and *solution*: explain this change in your presentation.

## What the results say

**Zero-shot classification**: the model gives the same label as you for

- **A. Relational dynamics: 14 of 71 chunks (20%)**
- **B. Understanding and adaptation: 11 of 71 chunks (15%)**

It never chooses five of your labels: *robot autonomy*, *cooperation*, *trust*, *robot misunderstanding*, *technical intervention*. Where you see *trust* (9 chunks), it says *conflict*, *care* or *mistrust*. With so little agreement, don't present the model's labels as "what the AI finds in the stories": the interesting part is where and why you disagree.

**TF-IDF**: on average, only 4–5 of the 15 top lemmas are the same as with the whole stories, and many occur only 2 or 3 times. Present the version with the whole stories, and use this one to show how much the result depends on the passages you choose.

## To do before the presentation (18.12)

1. **Read the disagreements** in `results/disagreements.csv` and fill in the column `why` for 10–15 of them. This is the heart of your question ("when our takeaways differ, what might this show us?"). Three types to look for:
   - the model is wrong: `Liar!_3` (you *trust*, the model *conflict*);
   - both labels are defensible: `Reason_4` (you *robot autonomy*, the model *conflict*);
   - you know more than the chunk says: `Escape!_5` (you *robot autonomy*, but the chunk does not mention any robot).
2. **Annotate the last chunk**, `The Evitable Conflict_8`, or write in `human_notes` why it has no labels.
3. **Mark the TF-IDF lemmas** `yes` / `no` in `tfidf_validation.csv` (whole stories, in the main folder). The file for the chunks is optional.
4. **Report the numbers with their limits**: 71 chunks, one annotator, passages chosen by you, model `facebook/bart-large-mnli`.

## What can still be improved

Not needed for the presentation, but good material for your self-assessment paper.

- **Definitions**: some labels are two sides of the same scene (*human authority* / *robot obedience*, *mistrust* / *conflict*). When both fit, which one wins? Add a rule, a clear example and a difficult example per label.
- **Chunks where humans and robots do not interact**: e.g. `Runaround_7` (Powell and Donovan decide who will go out) or `The Evitable Conflict_6` (about companies and provinces). Add a label `none`, or choose other passages.
- **Your doubts**: `human_notes` is empty. The chunks where you hesitated are probably the most interesting ones.
- **A larger model**: your question is about "frontier LLMs", and this model is not one. An LLM with your definitions in the prompt (as in session 8), on the same chunks and ground truth, would be the natural next step.

**Small corrections**
- Spelling of the labels: *negotation* (2), *hhuman adaptation* (1), *unexpected behavior* (1, the rubric has *behaviour*). The notebook corrects them; next time, copy and paste them from the rubric.
- `Little Lost Robot_4` stops in the middle of a sentence, and two page numbers are still in the text (`40` in `Reason_4`, `72` in `Liar!_7`).
