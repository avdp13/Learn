# Mistakes

This folder stores mistakes made during quizzes in `overhoring.py`.

## How it works

When you answer a question incorrectly, the corresponding word and its correct answer are saved in a file in this folder.

The files use the same names as the original dictionaries.

For example:

- `woorden_en.json` in `Dicts/`
- `woorden_en.json` in `Dicts/mistakes/`

This allows Learn to connect mistakes to the dictionary in which they occurred.

## File format

Mistake files are `.json` files containing a JSON object. The object stores the entries that were answered incorrectly.

For example:

```json
{
    "hello": "hallo",
    "goodbye": "tot ziens"
}
```

Only words that were answered incorrectly are stored.

## Reviewing mistakes

When you start another quiz using a dictionary that has saved mistakes, Learn can offer to test you on those mistakes again.

If you answer all the saved mistakes correctly, the corresponding mistake files are deleted.

## Git

The `.json` files in this folder are ignored by Git through the repository's `.gitignore` file.

This means your personal mistakes are not uploaded to the repository.
