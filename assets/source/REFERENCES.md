# Reference point for the README plates

**What the repo is for:** moving what one AI learned with you into another AI,
without carrying personal data or malware, and without overwriting what the
receiver already knows. Readers are developers and heavy AI users.

**Kept:** the README text and section order; the plates replace the ASCII flow.

**Reference point:** the owner's own metaphor from the first brief: an AI account is an
empty building; every chat adds or removes walls and furniture; the record of those
changes can rebuild the same rooms in a new building and improve on them. The file
format was already called a blueprint.

## Translation table

| Reference | Mechanism on the page | Where | Not taken |
|---|---|---|---|
| Cyanotype blueprint | Prussian blue ground with uneven exposure and a brushed coating edge on cream paper; chalk white pen lines that swell and taper | all plates | drafting software look, perfect vectors, grid overlays everywhere |
| The empty building | the old account in section: rooms named after what it learned, each with a small drawn object | Plate I | isometric 3D, icons |
| Hatching means "not in this contract" | the personal room is hatched and stays behind; the sheet carries only unhatched rooms | Plate I (signature) | padlocks |
| Renovation drawings: existing solid, new thin, demolish dashed | the merge rules as a legend: existing kept, new added, same id ghosted and skipped, conflict drawn beside, demolish crossed out because it never happens | Plate III | red and green diff colours |
| Floor plan with door swings and dimension lines | the pipeline as five rooms in a row; each dimension line is labelled with its real command | Plate II | a generic left to right arrow flow |
| The building inspector | one warm colour only: a gold stamp where the gate passes or stops a sheet | Plates I to III | warning icons |
| Title block | project, sheet, drawing and "scale: one account : one blueprint" in the corner of every sheet | Plates I to III | |

## Signature

The hatched personal room that does not travel joins the reference (architectural
hatching for work outside the contract) to what the product does (select boxes,
personal items unticked). Swap in another tool's name and the drawing stops making
sense, because the rooms are this tool's own sources and the legend is its merge rule.

## Redraw

```
pip install pillow          # rsvg-convert must be on PATH (librsvg)
# font: github.com/google/fonts/tree/main/ofl/architectsdaughter -> ~/.fonts/
python3 assets/source/draw_plates.py
```

Output is deterministic: the same seeds draw the same lines.
