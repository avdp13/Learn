# Dictionaries

This folder contains the vocabulary lists and concept dictionaries used by Learn.

## File format

Each dictionary is stored in a `.json` file. The file contains a JSON object with key-value pairs.

Each entry consists of a key and a value:

```json
{
    "foreign word or concept": "Dutch translation or definition",
    "another word": "another translation"
}
```

The key is the word or concept that Learn asks you about. The value is the corresponding translation or definition.

The files are read and written using Python's built-in `json` module.

## Creating and managing dictionaries

Dictionaries can be created and managed using `dicts_beheer.py`.

You can:
- Create a new dictionary.
- Enter words manually.
- Import vocabulary from Studygo.
- View existing entries.
- Add, edit or remove entries.
- Delete an entire dictionary.

## File naming

The last two letters of a dictionary's filename indicate its language or subject. Learn uses these abbreviations to determine how the quiz should work.

Some examples:

| Abbreviation | Subject |
|---|---|
| `du` | German |
| `en` | English |
| `fa` | French |
| `la` | Latin |
| `gr` | Ancient Greek |
| `gs` | History |
| `ak` | Geography |
| `bi` | Biology |
| `es` | Esperanto |

For example, `woorden_en.json` is an English vocabulary list.

## Mistakes

Mistakes made during quizzes are stored separately in the `mistakes` subfolder. See [`mistakes/README.md`](mistakes/README.md) for more information.
