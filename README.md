# OEIS Polyominoes Index Visualization

An interactive graph of the OEIS entries on polyominoes, polyiamonds, polyhexes, polycubes and
polyominoids, built with D3, with the formulas, references, OEIS users and Iwan Jensen's series
files that link the entries.

## Files

- `index.html`: the page, with D3 and the data inlined; it opens from disk and loads nothing over
  the network
- `page.html`: the page template
- `viz.py`: the build script, with subcommands `clone`, `index`, `universe`, `graph` and `html`
- `index.tsv`, `universe.tsv`, `graph.json`: the index entries, the entries in the graph, and the
  graph's nodes and links
- `vendor/d3.min.js`: D3 7.9.0, under its ISC license (`vendor/LICENSE-d3.txt`)
- `.github/workflows/pages.yml`: publishes `index.html` to GitHub Pages on every push to `main`

## Build

Each subcommand prints what it would do; `--run` does it.

```
python3 -I viz.py clone --run
python3 -I viz.py index --run
python3 -I viz.py universe --run --unlinked all
python3 -I viz.py graph --run --records ~/charlesreid1/oeis
python3 -I viz.py html --run
```

`clone` makes a shallow, sparse clone of github.com/oeis/oeisdata in `data/` (2.1 GB, ignored by
git). `graph` reads each entry's status from the records of the oeis repo (`jensen/`, `holey/`,
`a000104/`); `--records` gives that repo's path.

## License

The code is under the MIT License (`LICENSE`). The data drawn from the OEIS is under the Creative
Commons Attribution-ShareAlike 4.0 license, as the OEIS data repository github.com/oeis/oeisdata
states.
