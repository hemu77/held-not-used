# How to read and cite a paper

## Read in three rounds

1. **Five minutes.** Title, abstract, figures, last paragraph of the introduction. Write one sentence: what is the question?
2. **Thirty minutes.** Method and main table. Write: which models, how many cases, compared with what?
3. **Only if it matters for us.** The appendix and the limits. Many important facts are there. We once called a paper "only correlational", but its Appendix F had real swaps (E-003 in [`ERRORS.md`](../../ERRORS.md)).

You will not understand everything the first time. Nobody does. Mark the line, look in [Words](../learn/glossary.md), and ask after 30 minutes, not after three days.

## Six questions for every paper

1. Did they **read** something inside, or **change** something, or only look at answers?
2. What would the result look like if their idea was wrong? Did they test that?
3. How many independent cases? Prompts from one graph are not independent.
4. What is the strongest simple opponent? Did they compare with it?
5. Does it hold on more than one model?
6. Is it reviewed, or a preprint?

## Cite honestly

- Open the paper. Read the exact part. Only then cite.
- Say what they did, in their setting: "in a small Othello model", "in one 8B model".
- Copy numbers with their meaning, and check them in the newest version.
- If there is a reviewed version, cite that and not the preprint.
- Do not write "proves". Papers show, report or find.
- If a paper is against us, cite it first and clearly.

In LaTeX: `\citep{luo}` gives (Luo et al., 2026), `\citet{luo}` gives Luo et al. (2026). The key is in the line under the title of each card.

## Add a paper to the library

1. Search on [Consensus](https://consensus.app) and check that the paper is not already in [the table](all_papers.md).
2. Add one record in `papers.json`. Copy the shape of a neighbour. All facts must come from text which you have in front of you.
3. Be honest in `read`: `abstract`, `excerpts` or `full text`.
4. Run `uv run python scripts/build_library.py`. It writes the card, the table and `paper/refs.bib`. Never edit these by hand.
5. In a page of this folder you can write `[@luo]` with your key. The script turns it into a link.
6. Run `uv run hnu check` and open a pull request.

**Did you read a full paper?** Then improve its card and change `read` to `full text`. This is one of the most useful small jobs here.

## Reading note

Copy this into your issue when you finish a paper:

```text
Paper and version:
Question in one sentence:
What they changed or measured:
Main number, with its meaning:
What would make it wrong:
What it changes for our Test 1, 2 or 3:
One thing I did not understand:
```
