# OEIS Polyominoes Index Visualization

https://charlesreid1.github.io/oeis-polyominoes-index-viz/ draws 1,642 entries from the OEIS (the
On-Line Encyclopedia of Integer Sequences) on polyominoes, polyiamonds, polyhexes, polycubes and
polyominoids as an interactive graph, using the D3 JavaScript library. Links join entries that
cross-reference each other, share a formula or a reference, credit the same OEIS user, or use
Iwan Jensen's series files.

## Files

- `index.html`: the built page, with D3 and `graph.json` inside it, so it opens from disk and
  makes no network requests
- `page.html`: the template for `index.html`
- `viz.py`: the build script
- `index.tsv`: entries listed on the OEIS index pages for polyominoes, polygons, animals and
  polyforms
- `universe.tsv`: entries in the graph
- `graph.json`: nodes and links of the graph
- `polyform-diff.md`: graph entries missing from the Polyform Index, and Polyform Index entries
  that are dead, unknown or outside the graph
- `vendor/d3.min.js`: D3 7.9.0, under the ISC license in `vendor/LICENSE-d3.txt`
- `.github/workflows/pages.yml`: publishes `index.html` to GitHub Pages on every push to `main`

## Build

```
python3 -I viz.py clone --run
python3 -I viz.py index --run
python3 -I viz.py universe --run --unlinked all
python3 -I viz.py graph --run --records ~/charlesreid1/oeis
python3 -I viz.py html --run
python3 -I viz.py diff --run
```

Without `--run`, a subcommand prints its steps and writes nothing.

1. `clone` makes a shallow, sparse clone of https://github.com/oeis/oeisdata in `data/` (2.1 GB,
   ignored by git).
2. `index` reads the polyomino, polygon and animal lines of the OEIS index
   (https://oeis.org/wiki/Index_to_OEIS:_Section_Pol and
   https://oeis.org/wiki/Index_to_OEIS:_Section_Am) and the polyform index pages
   (https://oeis.org/wiki/Polyform-index), and writes `index.tsv`.
3. `universe` follows cross-references out from A000105, A000104 and A006724 and writes
   `universe.tsv`. With `--unlinked all`, `universe` also keeps index entries that no
   cross-reference path connects to those three entries.
4. `graph` writes `graph.json`, taking each entry's status from the `jensen/`, `holey/` and
   `a000104/` folders of the `charlesreid1/oeis` repo on git.charlesreid1.com. `--records` gives
   the path to a checkout of `charlesreid1/oeis`; without `--records`, `graph` looks for an `oeis`
   folder beside this repo.
5. `html` puts `vendor/d3.min.js` and `graph.json` into `page.html` and writes `index.html`.
6. `diff` reads every page of the Polyform Index by following its links from the main page,
   compares the pages with `universe.tsv`, and writes `polyform-diff.md`. That file lists the graph
   entries that appear on no Polyform Index page, grouped by the OEIS index line they came from,
   and the Polyform Index entries that are dead in the OEIS, missing from the oeisdata clone, or
   outside the graph.

## License

The code is under the MIT License (`LICENSE`). Data drawn from the OEIS is under Creative Commons
Attribution-ShareAlike 4.0, the license stated in https://github.com/oeis/oeisdata.
