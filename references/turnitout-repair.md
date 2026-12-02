# Turnitout repair checklist

Turnitout rewrites at the word and sentence level. Some of what it does is fine and should stay. Some of it breaks meaning. The goal is the smallest edit that restores meaning while keeping as many of its word choices as possible.

Always work with two files open: the Turnitout output and `<name>.pre-turnitout.<ext>`.

## Keep

- Synonyms that are grammatical and say the same thing.
- Changed sentence length or clause order, as long as the logic still runs the same way.
- Plainer wording.

## Undo

1. **Added filler.** Delete phrases that add nothing: "broadly speaking", "in real-world scenarios", "on the whole", "As, well,", "And thus", "in actual application", "in a sense", "to a certain extent" when the original had no hedge.
2. **Broken order.** If two sentences were swapped and the second now refers back to something that has not been said yet, or a pronoun ("it", "this", "they") now points at the wrong noun, restore the original order or name the noun.
3. **Lowercased names and acronyms.** "python", "cnn", "turnitin", "philippines" go back to their proper form. Check every acronym against the original.
4. **Citation separators.** `(Lee, 2021; Kim, 2023)` must not become `(Lee, 2021. Kim, 2023)` or `(Lee, 2021, Kim, 2023)`. Restore semicolons, "et al.", page numbers, and year letters (2021a).
5. **Renamed headings.** Required headings ("Objectives", "Methodology", "Results") go back exactly. It once turned "Objectives" into "Aims".
6. **Changed facts and metrics.** Accuracy, precision, recall and F1 are different numbers; it once swapped "accuracy" for "precision". Same for mean and median, increase and decrease, more and less, most and many, cause and correlation.
7. **Changed numbers.** Any digit, unit, percentage, sample size, date or range.
8. **Changed quotes.** Direct quotes go back word for word.
9. **Grammar it broke.** Subject and verb agreement, articles, tense shifts mid-paragraph.

## Check

- Pull every number from both files and compare the lists in order. A short script is fine (for example a regex for `\d[\d.,%]*`).
- Pull every parenthetical citation and every reference-list entry from both files and compare.
- Read each repaired paragraph once out loud. If it still sounds wrong, rewrite that sentence from the pre-Turnitout version, keeping Turnitout's words where they fit.
- Scrub the result (stage 1). Turnitout output often carries no-break spaces and curly quotes.
