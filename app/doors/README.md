# doors

The ways in: each folder faces one thing outside the app. `browser/` is the API the browser calls, `disk/` is Storage, the only code that reads or writes `data/`, `model/` talks to the language model, and `folders/` walks a folder on the server's machine.

What it needs: the center, the faculties and the desk. What it gives: the hall's way to and from each thing outside.

## Rules

- It may import `center/`, `faculties/` and `desk/`, never `screen/` or `tools/`. `browser/app.py` and `browser/routes/setting.py` still import `screen/`; `tools/test_import_direction.py` lists them as known exceptions.

## In the principle's words

- **Word:** porticos
- **Relative to:** `app/`
- **Test:** A portico: what lies outside reaches the hall only through them
- **Held by:** `app/`
- **Holds:** `browser/`, `disk/`, `model/` and `folders/`, as a six

The words are in `workflow/global-standards/STELLATA.md` and `workflow/global-standards/STELLATA_DEFINITIONS.md`; every role is in `workflow/docs/03-architecture.md` § 1.
