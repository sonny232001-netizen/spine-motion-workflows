# Working in this repository

Use the corresponding folder under skills as the source of truth. For project work follow the requested scope, preserve original art, and describe unverified native behavior accurately. Read only references relevant to the task. The examples use synthetic data.

Before changing the toolkit, identify the behavior to improve and check for an existing note. Keep SKILL.md short and self-contained. Keep tools offline by default. Add a regression test for reproducible failures and label uncertain remedies. Never add private artwork, personal identifiers, chat logs, credentials or local project paths.

Run `python -m unittest discover -s tests -v` and try an affected example. Check both install targets in a fresh destination. Changes to generated copies in an installed project do not update the canonical sources.
