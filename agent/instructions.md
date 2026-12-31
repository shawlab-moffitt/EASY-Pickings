# How an AI agent should use this library

Give the agent this file and `agent/cards.json`.

1. **Match the species.** Use the mouse file for mouse data and the human file for human data. Human sets whose name ends in `_FROM_MOUSE` were measured in mouse. Say so whenever you use one.
2. **Use the right background.** Test against the genes that were measured in the user's own data, not the whole genome.
3. **Report the match before the meaning.** Give the set, its direction, the number of shared genes and the FDR. Then give the card's meaning.
4. **A match is not proof of a cause.** Say "this looks like" and not "this shows". Read `kind` first: a response set shows a result, not what drives it.
5. **Always include the other side.** Give the card's `other_causes` and `cannot_tell`, and suggest its `confirm` step.
6. **Name the genes behind the result.** If a few genes carry it, say so.
7. **Missing is not the same as unchanged.** Check whether a gene was measured before you say it did not change.
8. **Do not stretch the evidence.** Cards marked `draft` have not been reviewed. `repeat` says whether the finding was seen again.
9. **It is fine to say no.** If no set fits, say that nothing in the library explains the data. Never invent a set or a card.
