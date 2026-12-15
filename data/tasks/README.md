# Tasks

- `manifest.jsonl`: one task per real text + real diagram pair, built by `python3 tools/make_text_tasks.py`
  (field reference: `spec/BENCHMARK_SPEC.md` section 2).
- `prompts/<task_id>.en.md`: a fixed line naming the diagram kind, then the text people wrote (unchanged).
  `prompts/<task_id>.id.md`: the same with the text translated into Indonesian by Claude (AI).
- `curation/archimate_views.json`: the ArchiMate views considered, with keep/drop and the reason.
- `rounds/<round>.json`: the tasks of a benchmark round (3 random test tasks per category, seed recorded),
  drawn with `python3 tools/sample_round.py`.
- `template/`: the earlier prompts that listed the answer key's elements one by one (`tools/make_tasks.py`). Kept for
  reference and later datasets; not scored, because a user would never write such a prompt.
