# Learn

**Learn** is a collection of Python scripts I created to help me study and practise different school subjects. Its main purpose is to make learning vocabulary and concepts easier through interactive quizzes.

The project currently supports French, English, German, Esperanto, Latin and Ancient Greek vocabulary, as well as concepts from history, geography and biology. It also includes separate tools for practising English irregular verbs and typing Ancient Greek characters.

Learn is primarily developed for my own studies, but I also want to make it accessible to other students who want to practise their school material.

---

## Example

**Example of using `overhoring.py`:**

<img src="overhoring-example.gif" alt="Example of an interactive quiz using Learn">

---

## Project structure

```text
Learn/
│
├── Dicts/
│   └── mistakes/
│
├── dicts_beheer.py
├── overhoring.py
├── oud-grieks_typen.py
└── irregular_verbs_en.py
```

## Scripts

### dicts_beheer.py

This script is used to manage the vocabulary and concept dictionaries stored in the `Dicts` folder.

When started, the user can enter the name of a dictionary they want to create or manage. The program checks whether this dictionary already exists.

If the dictionary does not exist, the user can create a new one in one of two ways:

- **Manual entry:** Enter words or concepts line by line, separating each entry with an equals sign (`=`). The word in the foreign language or the concept comes first, followed by its Dutch translation or definition.
- **Studygo import:** Import an existing vocabulary list from Studygo by copying its contents from the print view and pasting them into the program.

If the dictionary already exists, the program displays its entries and offers several options:

- **View:** Display the contents of the dictionary.
- **Add:** Add new entries.
- **Edit:** Replace an existing entry by selecting its number.
- **Remove:** Delete an individual entry.
- **Delete:** Delete the entire dictionary file.

All changes are saved directly to the corresponding `.json` file in the `Dicts` folder, so the dictionaries can be used by `overhoring.py` afterwards.

### overhoring.py

This is the main quiz script.

It allows users to practise the vocabulary and concepts stored in the `Dicts` folder. The user selects one or more dictionaries, and the script reads their contents and uses them to generate questions. Multiple dictionaries can be combined as long as they belong to the same language or subject.

The script determines which language or subject a dictionary belongs to by checking the last two characters of its filename. Each language or subject has its own abbreviation.

It also keeps track of mistakes made during a session, allowing them to be practised again later.

**Speech functionality:**

The script can optionally read questions and other displayed text aloud using `espeak-ng`. This allows users to practise vocabulary and concepts while listening, in addition to reading the questions and answers.

### oud-grieks_typen.py

This script makes it easier to type Ancient Greek characters using a regular keyboard.

It uses the Python `keyboard` library to detect keyboard input and replace certain characters with their corresponding Greek letters.

For example, typing `a` replaces it with the Greek letter alpha (α). The replacement happens almost instantly, making it barely noticeable.

### irregular_verbs_en.py

A separate script for practising English irregular verbs.

For school, I have to learn 101 irregular verbs, including their base form, past simple and past participle.

I kept this separate from `overhoring.py` because irregular verbs require a different data structure and a different type of exercise. The main quiz script wasn't designed for this.

---

## Dictionaries

The `Dicts` folder contains the dictionaries used by `overhoring.py`.

Each dictionary is stored as a `.json` file. A dictionary contains key-value pairs: the word or concept to be asked is the key, and its Dutch translation or definition is the value.

For example:

```json
{
    "example": "Dutch word",
    "French word": "example"
}
```

The files are read and written using Python's built-in `json` module.

### Mistakes

The `mistakes` subfolder stores mistakes from previous quiz sessions.

These are saved as `.json` files containing the entries that were answered incorrectly. `overhoring.py` can use these files to test previously missed answers again.

---

## School Textbooks and Methods

The learning materials in Learn are based primarily on the textbooks and teaching methods used in VWO Gymnasium 2.

The following books and methods provide the basis for the vocabulary lists, concepts and other learning materials:

| Subject       | Textbook / Method                                       | Publisher               |
| ------------- | ------------------------------------------------------- | ----------------------- |
| Biology       | *Nectar Biologie 2–3 VWO*, 5th edition                  | Noordhoff               |
| German        | *Na klar! MAX*, parts A and B, VWO Gymnasium 1–2        | Malmberg                |
| English       | *Insight Pre-Intermediate*, Student's Book and Workbook | Oxford University Press |
| French        | *Grandes Lignes 6.1*, VWO 2, activity books A and B     | Noordhoff               |
| Ancient Greek | *Pallas 2 – Griekse taal en cultuur*, 6th edition       | Eisma Edumedia          |
| Latin         | *Minerva 2 – Latijnse taal en cultuur*, 2nd edition     | Eisma Edumedia          |
| Geography     | *De Geo 2 VWO*, 10th edition                            | ThiemeMeulenhoff        |
| History       | *FORUM Geschiedenis – Leerboek Gymnasium/VWO+ 2*        | Boom                    |

These materials are independently created for personal study purposes. Textbook titles and publishers are mentioned for identification purposes only. Learn is not affiliated with or endorsed by these publishers.

---

## Future plans

<details>
<summary>Click here to expand the feature list</summary>

- [ ] Create a script to generate PDF flashcards from vocabulary dictionaries.

</details>

---

## Development and Credits

All Python code in this project was written by me. During development, I occasionally looked up documentation, examples and solutions to programming problems to learn how to implement certain features.

The README was largely written with the help of ChatGPT, which assisted with describing the project, explaining the scripts and improving the documentation.

The code itself, however, is my own work.

---

## Requirements

The scripts require Python 3.

Some scripts require additional dependencies:

- `oud-grieks_typen.py`: Python `keyboard` library (`pip install keyboard`).
- `overhoring.py` (optional speech functionality): `espeak-ng`, which must be installed separately on your system.
