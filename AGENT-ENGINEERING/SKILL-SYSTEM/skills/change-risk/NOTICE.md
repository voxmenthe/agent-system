# Notice

`change-risk` is adapted from the `merge-risk` skill in
[warpdotdev/common-skills](https://github.com/warpdotdev/common-skills) at
revision `8792394ff1b655e0af451b8fabb68ef0cfcbd208`, Copyright (c) 2026
Denver Technologies, Inc. That skill credits Matt Pocock's `pr` skill
([mattpocock/skills](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md)),
Copyright (c) 2026 Matt Pocock, for its blast-radius and one-way/two-way door
wording. Both are used under the MIT License in [`LICENSE`](LICENSE).

The local adaptation:

- rates commits (the main use), ranges, branches, working-tree changes, and
  pull requests, defaulting to the current branch's unpushed commits;
- judges Alignment against the user's intent, found in the invocation, the
  originating request, or session history, with commit messages, PR
  descriptions, and issues demoted to the author's account of that intent;
- counts only observed verification evidence, and prices rollback by whether
  the commit is local, pushed, or built on;
- adds a read-only authority boundary, an `Intent:` output line, and
  explicit-only invocation metadata.

The five categories, verdict scales, weights, thresholds, and internal score
follow the source.
