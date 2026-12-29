# Learn

**Learn** is a collection of Python scripts I created to help me study and practise different subjects. It started as a personal project and is mainly focused on making vocabulary and concepts easier to learn through interactive quizzes.

The project currently includes vocabulary for French, English, German, Esperanto, Latin and Ancient Greek, as well as concepts from history, geography and biology. There are also separate tools for practising English irregular verbs and typing Ancient Greek characters.

## Example

Example of using `Overhoring.py`:

<img src="overhoring-example.gif" alt="Example of Overhoring.py">

## Features

- Practise vocabulary and concepts with interactive quizzes.
- Choose which dictionary you want to practise.
- Review mistakes from previous quiz sessions.
- Browse the available dictionaries and add new entries with `Bijvoegen.py`.
- Practise with spoken prompts using `Overhoring_praten.py`.
- Practise English irregular verbs.
- Type Ancient Greek characters using a regular keyboard.

## Project structure

```text
Learn/
│
├── Dicts/
│   └── Mistakes/
│
├── Bijvoegen.py
├── Overhoring.py
├── Overhoring_praten.py
├── OudGrieks_typen.py
└── Irregular_verbs_En.py
```

The `Dicts` folder contains the vocabulary and concept dictionaries. The `Mistakes` subfolder is used to store mistakes from quiz sessions.

## Getting started

You need **Python 3** to run the scripts.

1. Download the repository using **Code → Download ZIP** on GitHub.
2. Extract the ZIP file.
3. Open a terminal in the extracted `Learn` folder.
4. Run the script you want to use. For example:

```bash
python Overhoring.py
```

Run the scripts from the main `Learn` folder so that they can find the `Dicts` folder.

You can also use the project in an environment such as JupyterLab, provided that the environment supports running Python scripts and has the required dependencies installed.

### Additional dependencies

Some scripts need extra software:

- `OudGrieks_typen.py`: the Python `keyboard` library. Install it with `pip install keyboard`. Depending on your operating system, it may also require additional permissions.
- `Overhoring_praten.py`: `espeak-ng`, which must be installed separately on your system.

## Scripts

### `Bijvoegen.py`

This script helps manage the dictionaries in the `Dicts` folder. It provides an overview of the available dictionary files and allows me to add new vocabulary or concepts.

Entries are entered one per line, with the word or concept in the other language first, followed by an equals sign and its Dutch translation or explanation:

```text
example = Dutch word
French word = example
```

The script converts the entries into a Python dictionary and saves them in a `.txt` file. For example:

```python
{
    'example': 'Dutch word',
    'French word': 'example'
}
```

### `Overhoring.py`

This is the main quiz script. It lets me practise the vocabulary and concepts stored in the `Dicts` folder.

The user selects a dictionary, and the script reads its contents and converts them into a Python dictionary. It determines the language or subject from the last two characters of the filename; each language or subject has its own abbreviation.

The script also keeps track of mistakes made during a session, so that they can be practised again later.

### `Overhoring_praten.py`

This script works similarly to `Overhoring.py`, but uses `espeak-ng` to read aloud the text displayed in the terminal.

### `OudGrieks_typen.py`

This script makes it easier to type Ancient Greek characters using a regular keyboard.

It uses the Python `keyboard` library to detect keyboard input and replace certain characters with their corresponding Greek letters. For example, typing `a` replaces it with the Greek letter alpha (α).

### `Irregular_verbs_En.py`

A separate script for practising English irregular verbs.

For school, I have to learn 101 irregular verbs, including their base form, past simple and past participle. I kept this separate from `Overhoring.py` because irregular verbs require a different data structure and a different type of exercise.

## Dictionaries

Each `.txt` file in the `Dicts` folder contains a text representation of a Python dictionary with vocabulary or concepts.

For example:

```python
{
    'example': 'Dutch word',
    'French word': 'example'
}
```

### Mistakes

The `Mistakes` subfolder stores mistakes from quiz sessions. These are saved as `.txt` files containing Python lists. `Overhoring.py` can use these files to test previously missed answers again.

## School materials

Some of the vocabulary and concepts in Learn are based on material used at school. For example, German vocabulary can be based on the **Na Klar VWO Gymnasium** method. The exact dictionaries available depend on the files included in the `Dicts` folder.

## Contributing

Learn is a personal project, but suggestions and contributions are welcome.

If you want to add vocabulary or concepts, you can create or extend a dictionary in the `Dicts` folder, or use `Bijvoegen.py` to add entries. Please keep the existing dictionary format so that the quiz scripts can read the files.

For code changes, you can fork the repository and submit a pull request. You can also open an issue to suggest a feature or report a problem.

## Future plans

- [ ] Create a script to generate PDF flashcards from vocabulary dictionaries.

## Completed features

- [x] Make `Bijvoegen.py` provide an overview of the files in `Dicts`.
