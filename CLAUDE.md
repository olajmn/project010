# Project Instructions

The following reusable standards apply to all source code and documentation
work in this project. They are general and project-independent — see
`global-standards/` for the standalone copies.

@global-standards/AI_COLLABORATION_GUIDE.md

The other three standards are not loaded here. The hook in
`.claude/settings.json` (`tools/before_writing.py`) gives each before the
first write of its kind in a session. Read them when planning or reviewing
a change to such a file:

- `global-standards/WRITING_STYLE_GUIDE.md` and
  `global-standards/_CONTENT_HIERARCHY.md`, for Markdown
- `global-standards/CODE_STYLE_GUIDE.md`, for source code

Files are written with Write and Edit, not in a shell (`sed -i`, `cat >`),
so the hook sees every write.

Where a general standard conflicts with this project's own rules or
settled decisions, the project-specific files below take precedence:

@CONVENTIONS.md
@COLLABORATION.md

To review a finished step, follow `REVIEW.md`; `/review-step` is a shortcut
for it.

Apply the standards above to new and modified files; do not rewrite
existing files just to conform to them.
