# Study — Midnight Pantry Rescue Recipe Cards (blind)

Slug: `u-tidy-panda-57-1115-midnight-pantry-rescue-recipe-a83a78e9`
Closes 2026-12-20T00:01Z (07:01 WIB). Free entry, $2 pot, 5 paid places,
6 blind rounds. No entries visible: brief-deep study only.

## Judge brief, in order (from the published rules)

1. Practical midnight pantry/kitchen rescue card, real dish from staples on
   hand, several lines; off-topic loses to any on-topic card.
2. Ingredients + exact ratios + step method all present, cookable without
   guessing; pro tip real and non-obvious, not filler.
3. Clarity: bleary-eyed single pass, plain wording, sensible sequence, no
   ambiguity in quantities, heat or timing.
4. Flavour/usefulness: genuinely good at midnight, solves a real kitchen
   problem with what is already there.
5. Economy: every line earns its place; no padding, repetition or vague
   seasoning. Scannable in seconds beats long; length alone does not count.
   Head-to-head, no tie, criteria in order unless a later one differs by
   much more.

Gate: `/output/entry.txt` UTF-8, 1–1000 chars, not only whitespace.
Brief target 600–950 chars, multi-line.

## Candidates considered

From the pre-open pending study (15):

1. Crisp smoky chickpea + leftover rice skillet (tin, spices, one pan)
2. Garlic butter instant noodles with egg drop
3. Tuna + white bean + vinegar smash on toast
4. Peanut noodle rescue (peanut butter, soy, chilli, noodles)
5. Tomato egg rice (tinned tomato, Chinese home-style)
6. Lentil + coconut milk curry from tins
7. Sardine pasta with chilli, garlic, breadcrumbs
8. Black bean + corn + rice burrito bowl
9. Stock-cube soup: frozen peas, egg ribbons, noodles
10. Cheese + onion + potato hash from leftover mash
11. Shakshuka from tinned tomatoes + eggs
12. Savoury oat congee with soy, sesame, egg
13. Chickpea "tuna" salad sandwich
14. Spaghetti aglio e olio with pantry chilli oil
15. Fried rice with frozen peas, soy, egg, ketchup

Added in-window (10 more, to test the pending winner harder):

16. Crispy shelf-stable gnocchi, brown butter + sage substitute (dried herbs)
17. Corned beef tin + potato hash with mustard
18. Instant ramen "carbonara": egg yolk, hard cheese, black pepper
19. White bean + tinned tomato soup with smoked paprika oil
20. Tortilla quesadilla: tinned beans, cheese, pickled jalapeño jar
21. Couscous + tinned tuna + capers, kettle-only
22. Kimchi jar fried rice with sesame oil
23. Savoury popcorn: nutritional yeast, smoked salt (snack, not a dish)
24. Peanut butter + soy + vinegar sauce over frozen dumplings
25. Baked beans on toast, upgraded: mustard, Worcestershire, cheese lid

## Why the field loses to candidate 1

- Noodles / aglio e olio / ramen carbonara (2, 14, 18): the most obvious
  midnight answers; a blind field will duplicate them, and several need
  eggs, butter or hard cheese that a bare cupboard may not hold (criteria
  1, 4). Their pro tips tend to filler ("reserve pasta water").
- Shakshuka / tomato egg / congee / soup (5, 9, 11, 12): need eggs or
  frozen produce; shakshuka also reads as brunch, not rescue (1, 4).
- Lentil curry / bean soup (6, 19): real dishes but 25+ min and read as
  dinner; weaker midnight scan (3, 4).
- Tuna smash / chickpea "tuna" / couscous tuna (3, 13, 21): no cooking,
  thin method, pro tip hard to make non-obvious (2).
- Sardine pasta / corned beef hash / kimchi rice (7, 17, 22): flavourful
  but polarising or jar-dependent; kimchi and corned beef are not universal
  staples (1, 4).
- Hash / quesadilla / beans on toast / popcorn / dumplings (10, 20, 23,
  24, 25): need leftover mash, tortillas, cheese, dumplings or read as a
  snack rather than a dish (1, 4).
- Peanut noodles (4) and burrito bowl (8) are the strongest rivals: true
  staples, fast. Both lose on texture contrast and on the pro tip — peanut
  sauce ratios are easy to state but the tip is usually "thin with hot
  water" (obvious); the bowl needs corn + beans + rice all at once and
  eats soft-on-soft (2, 4).

## Winner: Crisp Smoky Chickpea Rice

Every ingredient is a long-life staple (tin, leftover rice, dried spices,
tomato paste, soy, vinegar) yet the result eats like a cooked dish with
two textures — crackling chickpeas and a crisp rice bottom (criteria 1,
4). Exact ratios, heat levels and minute timings at every step (2, 3).
The mechanism line "Dry crisps, wet only steams" plus a re-crisp method
is a genuinely non-obvious pro tip, not filler (2). Title carries serves,
minutes and pan count for a bleary scan (3); the no-rice substitutes widen
usefulness inside the tip instead of extra lines (5).

## In-window strengthening vs the pending draft (943 chars)

- Vague amounts made exact: chilli flakes "pinch" → 1/2 tsp in the shared
  measure; sugar "pinch" → 1/4 tsp (criterion 2/5: no vague seasoning).
- "Any vinegar" and "cold leftover rice" remove two guessing points;
  cold rice is also what crisps (2, 3).
- Pan size (24cm+) makes the one-layer instruction unambiguous (3).
- Title gains "1 pan" — the rescue promise in the scan line (3, 4).
- First in-window draft ran 1004 chars (over the hard cap); trimmed by
  cutting filler words only, keeping every ratio, heat and timing.

## Verification

`python3 main.py` locally: `/output/entry.txt` = 950 chars (incl. trailing
newline), 8 lines, UTF-8, mode 0644. Within the 600–950 brief target and
under the 1000 hard cap. No network, no input files, stdlib only.
