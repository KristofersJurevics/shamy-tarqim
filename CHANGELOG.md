# Changelog

## 0.1.0

- `to_arabic` and `to_latin` convert `,` `;` `?` and `،` `؛` `؟` in both directions, only
  where the mark sits next to Arabic text unless `require_arabic=False`.
- `fix_spacing` removes spaces before punctuation and closing brackets, adds the missing space
  after punctuation, squeezes runs of spaces and strips trailing whitespace.
- `fix` does the conversion and the spacing in one call.
- `problems` reports Latin punctuation next to Arabic, bad spacing and unbalanced brackets
  without changing the text; the `--check` flag prints it and exits 1 when it finds something.
- `unbalanced` checks bracket nesting; `mirror` swaps brackets for the opposite direction.
- A command line for all of it.
