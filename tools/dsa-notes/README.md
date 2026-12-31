# DSA pattern notes

Source for `/notes/dsa/`: 29 chapters, 533 problems, each worked in Swift.

- `src/`: one Python module per chapter (`TOPIC` and `PROBLEMS`), plus the files they draw problems from.
- `export.py`: writes `content/notes/dsa/` (landing, chapter and problem pages) and `data/dsa.json`.

To change a note, edit its module in `src/` and run from the repo root:

```sh
python3 tools/dsa-notes/export.py
hugo server
```

The generated pages use the `dsa-home`, `dsa-chapter` and `dsa-problem` layouts in `layouts/notes/`
and the `approach` and `pattern` shortcodes in `layouts/_shortcodes/`.
