# Graph entries compared with the Polyform Index

`viz.py diff` compares the 1,642 entries of the graph (`universe.tsv`, from oeisdata commit 7d95608e7c of 2026-12-14) with the 1,948 entries that start a line or sit in a table row on the 26 pages of the Polyform Index (https://oeis.org/wiki/Polyform-index), read Dec 16 2026.

## Entries of the graph on no page of the Polyform Index

On neither the OEIS index nor the Polyform Index, linked to A000104, A000105 or A006724 by cross-references (46):

- A008855 Triangle T(n,k), n>=1, read by rows, where T(n,k) is the number of lattice polygons with area n and perimeter 2*k.
- A056261 Series for radius of gyration for lattice animals on square lattice.
- A057409 Number of self-avoiding polygons of area n with any number of (self-avoiding polygon) holes on square lattice (not allowing rotations).
- A096361 Total number of triangles in all polyiamonds with n triangles.
- A202015 Number of fixed polyominoes that can produce a repeating phenotype with 1, 2, or 4 90-degree turns.
- A259857 Triangle T(n,k), n>=1, 2<=k<=n+1, read by rows, where T(n,k) is the number of self-avoiding square-lattice polygons by area n and perimeter 2*k.
- A309159 Number of generalized polyforms on the snub square tiling with n cells.
- A323930 Polycyclic aromatic hydrocarbons: polyhexes made of n hexagons that do not have holes of size 1.
- A337415 a(n) is the number of ways to tile a size n triangle in the triangular grid with n n-cell polyiamonds, up to rotation and reflection of the triangle.
- A343208 a(n) = Sum_{k=1..n} k*A001168(k)*binomial(n-1,k-1), where A001168(k) is the number of fixed polyominoes with k cells.
- A343909 Number of generalized polyforms on the tetrahedral-octahedral honeycomb with n cells.
- A365906 Irregular triangle T(n,k) read by rows, n>=1, k>=1, in which row n lists in nonincreasing order the sum of the b values (described in A365835) of the cells of every free polyomino with n cells.
- A378344 Number of fixed site animals with n nodes on the nodes of the prismatic pentagonal tiling.
- A378362 Number of fixed site animals containing n nodes on the nodes of the cairo pentagonal tiling.
- A378416 Number of fixed site animals with n nodes on the nodes of the rhombille tiling.
- A379052 Number of fixed site animals with n nodes on the nodes of the floret pentagonal tiling.
- A379163 Number of fixed site animals with n nodes on the nodes of the tetrakis square tiling.
- A379178 Number of fixed site animals with n nodes on the nodes of the kisrhombille tiling.
- A379628 Total area between the free polyominoes with n cells and their bounding boxes.
- A379629 Sum of the lengths of the free polyominoes with n cells.
- A380597 Smallest side length of a square board on which Harary's generalized tic-tac-toe (or animal tic-tac-toe) for the free polyomino with binary code A246521(n+1) is a first-player win, or 0 if it is a draw for all board sizes.
- A380598 Number of moves required for the first player to win Harary's generalized tic-tac-toe (or animal tic-tac-toe) for the free polyomino with binary code A246521(n+1) on a square board of side length A380597(n), or 0 if it is a draw for all board sizes.
- A385265 Number of edge-connected components of polygonal cells in the pinwheel tiling up to rotation of the tiling.
- A385266 Number of edge-connected components of polygonal cells in the basketweave tiling up to rotation and reflection of the tiling.
- A392363 Smallest connected polyiamond containing all free n-iamonds under rigid motions of the triangular lattice.
- A395105 Number of free polyforms made with n squares and n triangles.
- A395263 Maximum number of sides of the convex hull of an n-cell polyomino.
- A395422 Minimum number of triangular cells in a connected polyiamond container that contains every fixed n-iamond as a translated subset.
- A395434 Minimum number of hexagonal cells in a connected polyhex that contains every one-sided n-hex as a rotation-and-translation subset.
- A395495 Minimum number of cells in a connected polyomino on the square grid that contains every fixed n-omino as a translated subregion.
- A396138 Minimum number of cells in a connected polyhex that admits an n-coloring such that every unordered pair of distinct colors shares at least one edge.
- A396884 Number of distinct smallest connected polyiamonds that contain every free n-iamond, up to rotations, reflections and translations of the triangular lattice.
- A397019 Number of free polyominoes with 4n cells that can be tiled by n copies of the I-tetromino (the 1 X 4 bar); equivalently, the number of n-fold multiples of the I-tetromino, counted up to rotation and reflection.
- A397020 Number of free polyominoes with 4n cells that can be tiled by n copies of the T-tetromino; equivalently, the number of n-fold multiples of the T-tetromino, counted up to rotation and reflection.
- A397021 Number of free polyominoes with 4n cells that can be tiled by n copies of the L-tetromino; equivalently, the number of n-fold multiples of the L-tetromino, counted up to rotation and reflection.
- A397022 Number of free polyominoes with 4n cells that can be tiled by n copies of the S-tetromino; equivalently, the number of n-fold multiples of the S-tetromino, counted up to rotation and reflection.
- A397065 Number of free polyominoes with n cells whose mirror curve consists of a single closed loop.
- A397706 Number of ways to tile an equilateral triangle of side n in the triangular grid with n congruent polyiamonds, up to rotation and reflection of the triangle.
- A397720 Number of free polyominoes with 3n cells that can be tiled by n copies of the straight (I) tromino; equivalently, the number of n-fold multiples of the I-tromino, counted up to rotation and reflection.
- A397722 Number of fixed polyominoes with 3n cells that can be tiled by n copies of the straight (I) tromino.
- A397723 Number of free polyominoes with 3n cells that can be tiled by n copies of the bent (L or V) tromino; equivalently, the number of n-fold multiples of the L-tromino, counted up to rotation and reflection.
- A397725 Number of fixed polyominoes with 3n cells that can be tiled by n copies of the bent (L or V) tromino.
- A398571 Number of fixed polyominoes with 2n cells that can be tiled by n dominoes.
- A398782 Number of free, vertex-based polyominoes that fit inside a disc of radius sqrt(A001481(n)) centered on a lattice site.
- A399345 Number of ways to tile an equilateral triangle of side n in the triangular grid with n congruent polyiamonds, where tilings that differ by a rotation or reflection of the triangle are counted as different.
- A399934 Six times the maximum area of the convex hull of a polyhex with n cells, where each hexagonal cell has area 1.

On the OEIS index (Section Am, line "animals") (38):

- A005774 Number of directed animals of size n (k=1 column of A038622); number of (s(0), s(1), ..., s(n)) such that s(i) is a nonnegative integer and |s(i) - s(i-1)| <= 1 for i = 1,2,...,n, where s(0) = 2; also sum of row n+1 of array T in A026323.
- A005775 Number of compact-rooted directed animals of size n having 3 source points.
- A006193 Number of n-node animals on cubic lattice.
- A006194 Number of n-node animals on f.c.c. lattice (invert A007199).
- A006801 Number of 2-dimensional directed compact animals of size n.
- A006861 Number of directed site animals on hexagonal lattice.
- A007193 Number of strict n-node animals on cubic lattice.
- A007194 Number of primitive n-node animals on cubic lattice.
- A007195 Number of strict n-node animals on b.c.c. lattice.
- A007196 Number of primitive n-node animals on b.c.c. lattice.
- A007197 Number of n-node animals on b.c.c. lattice.
- A007198 Number of n-node animals on f.c.c. lattice.
- A007199 Number of n-node animals on f.c.c. lattice.
- A010374 Number of directed site animals with no loops enumerated by area (or number of sites).
- A011789 Number of single-source directed animals of size n+1 on the lattice L_4, in which each vertex (i,j) has arcs to the four vertices (i+k,j+1), k = 0..3.
- A011790 Number of single-source directed animals of size n+1 on the lattice L_6, in which each vertex (i,j) has arcs to the six vertices (i+k,j+1), k = 0..5.
- A011791 Number of directed animals of size n+1 with source (0,0) on the lattice L_4 (arcs from (i,j) to (i+k,j+1), k = 0..3) that lie in the half-plane 2*i <= 3*j.
- A011792 Number of directed animals of size n+1 with source (0,0) on the lattice L_6 (arcs from (i,j) to (i+k,j+1), k = 0..5) that lie in the half-plane 2*i <= 5*j.
- A033565 Partially directed animals on the square lattice.
- A036908 Number of different compact source directed animals with 1 point on the bottom line.
- A038151 Bilateral directed animals in first and 8th octants.
- A038168 Number of "connected animals" formed from n triakis truncated tetrahedra connected along hexagonal faces in the triakis truncated tetrahedral honeycomb, allowing translations and rotations of the honeycomb.
- A038169 Number of "connected animals" formed from n triakis truncated tetrahedra connected along hexagonal faces in the triakis truncated tetrahedral honeycomb, allowing translations, rotations, and reflections of the honeycomb.
- A038170 Number of "connected animals" formed from n 6-gon connected truncated octahedra (or corner-connected cubes) in the b.c.c. lattice, allowing translation and rotations of the lattice.
- A038171 Number of "connected animals" formed from n 6-gon connected truncated octahedra (or corner connected cubes) in the b.c.c. lattice, allowing translation and rotations of the lattice and reflections.
- A038172 Number of "connected animals" formed from n rhombic dodecahedra (or edge-connected cubes) in the face-centered cubic lattice, allowing translation and rotations of the lattice.
- A038173 Number of "connected animals" formed from n rhombic dodecahedra (or edge-connected cubes) in the face-centered cubic lattice, allowing translation and rotations of the lattice and reflections.
- A038174 Number of "polyspheres", or "connected animals" formed from n rhombic dodecahedra (or edge-connected cubes) in the f.c.c. lattice, allowing translation and rotations of the lattice, reflections and 180 deg. rotations about a 3-fold symmetry axis of the lattice.
- A038180 Number of "connected animals" formed from n square- or hexagon-connected truncated octahedra in the b.c.c. lattice, allowing translation and rotations of the lattice.
- A038181 Number of "connected animals" formed from n 4-gon or 6-gon connected truncated octahedra in the b.c.c. lattice, allowing translation and rotations of the lattice and reflections.
- A038386 Number of "connected animals" formed from n 4-gon or 6-gon connected truncated octahedra in the b.c.c. lattice, allowing only translation of the lattice.
- A039700 Numbers k such that the largest power of 3 dividing k equals 3^omega(k).
- A039740 Lattice animals in the cubic diamond lattice (4 nearest neighbors), even-vertex-connected cubes.
- A039741 Number of fixed n-celled lattice animals in the b.c.c. lattice (8 nearest neighbors), or connected truncated octahedra, or vertex-connected cubes.
- A039742 Number of fixed n-celled lattice animals in the f.c.c. lattice (12 nearest neighbors), or connected rhombic dodecahedra, or edge-connected cubes.
- A055898 Triangle: Number of directed site animals on a square lattice with n+1 total sites and k sites supported in one particular way.
- A055907 Triangle: number of directed site animals on hexagonal net (honeycomb) with n total sites and k sites supported in one particular way.
- A055919 Number of directed site animals on hexagonal net (honeycomb) with n sites.

On the OEIS index (Section Pol, line "polygons"), on a lattice (26):

- A001335 Number of n-step polygons on hexagonal lattice.
- A001337 Number of n-step polygons on f.c.c. lattice.
- A001396 Number of 2n-step self-avoiding walks on diamond lattice ending at point with x = 0.
- A001397 Number of 2n-step self-avoiding walks on diamond lattice ending at point with x = 2.
- A001409 Number of 2n-step polygons on cubic lattice.
- A001413 Number of 2n-step self-avoiding cycles on the cubic lattice.
- A001667 2n-step polygons on b.c.c. lattice.
- A002895 Domb numbers: number of 2n-step polygons on diamond lattice.
- A002896 Number of 2n-step polygons on cubic lattice.
- A002898 Number of n-step closed paths on hexagonal lattice.
- A002899 Number of n-step polygons on f.c.c. lattice.
- A002931 Number of self-avoiding polygons of length 2n on square lattice (not allowing rotations).
- A005396 Number of 2n-step polygons on honeycomb.
- A005397 Number of n-step polygons on Kagome lattice.
- A005398 Number of n-step polygons on f.c.c. lattice.
- A006725 Number of n-celled polygons with perimeter 2n+2 on square lattice.
- A006726 Number of n-celled polygons with perimeter 2n on square lattice.
- A006772 Sum of spans of 2n-step polygons on square lattice.
- A006773 Sum of squared spans of 2n-step polygons on square lattice.
- A006774 Number of 2n-step polygons on honeycomb.
- A006781 Number of polygons of length 4n on Manhattan lattice.
- A006782 Number of polygons of length 4n on L-lattice.
- A006783 Maximally extended polygons of length 2n on cubic lattice.
- A007220 Almost-convex polygons of perimeter 2n on square lattice.
- A007221 Almost-convex polygons of perimeter 2n on square lattice.
- A007222 Almost-convex polygons of perimeter 2n on square lattice.

On the OEIS index (Section Pol, line "polyominoes, stack"; Section Pol, line "polyominoes; full list of sequences related to") (1):

- A001523 Number of stacks, or planar partitions of n; also number of weakly unimodal compositions of n.

On the OEIS index (Section Pol, line "polygons"), not on a lattice (36):

- A000939 Number of inequivalent n-gons.
- A000940 Number of n-gons with n vertices.
- A001002 Number of dissections of a convex (n+2)-gon into triangles and quadrilaterals by nonintersecting diagonals.
- A001004 Number of nonequivalent dissections of an (n+2)-gon by nonintersecting diagonals up to rotation and reflection.
- A002055 Number of diagonal dissections of a convex n-gon into n-4 regions.
- A002056 Number of diagonal dissections of a convex n-gon into n-5 regions.
- A002058 Number of internal triangles in all triangulations of an (n+1)-gon.
- A002059 Number of partitions of an n-gon into (n-4) parts.
- A002060 Number of partitions of an n-gon into (n-5) parts.
- A002293 Number of dissections of a polygon: binomial(4*n, n)/(3*n + 1).
- A002295 Number of dissections of a polygon: binomial(6n,n)/(5n+1).
- A002296 Number of dissections of a polygon: binomial(7n,n)/(6n+1).
- A002816 Number of polygons that can be formed from n points on a circle, no two adjacent.
- A003401 Numbers of edges of regular polygons constructible with ruler (or, more precisely, an unmarked straightedge) and compass.
- A003441 Number of nonequivalent dissections of a polygon into n triangles by nonintersecting diagonals rooted at a cell up to rotation.
- A003442 Number of nonequivalent dissections of an n-gon into (n-3) polygons by nonintersecting diagonals rooted at a cell up to rotation.
- A003443 Number of nonequivalent dissections of an n-gon into n-4 polygons by nonintersecting diagonals rooted at a cell up to rotation.
- A003444 Number of dissections of a polygon.
- A003445 Number of nonequivalent dissections of an n-gon into n-4 polygons by nonintersecting diagonals up to rotation.
- A003447 Number of nonequivalent dissections of an n-gon into n-3 polygons by nonintersecting diagonals rooted at a cell up to rotation and reflection.
- A003448 Number of nonequivalent dissections of an n-gon into n-4 polygons by nonintersecting diagonals rooted at a cell up to rotation and reflection.
- A003449 Number of nonequivalent dissections of an n-gon into n-3 polygons by nonintersecting diagonals up to rotation and reflection.
- A003450 Number of nonequivalent dissections of an n-gon into n-4 polygons by nonintersecting diagonals up to rotation and reflection.
- A003451 Number of nonequivalent dissections of an n-gon into 3 polygons by nonintersecting diagonals up to rotation.
- A003452 Number of nonequivalent dissections of an n-gon into 3 polygons by nonintersecting diagonals rooted at a cell up to rotation and reflection.
- A003453 Number of nonequivalent dissections of an n-gon into 3 polygons by nonintersecting diagonals up to rotation and reflection.
- A003454 Number of nonequivalent dissections of an n-gon by nonintersecting diagonals rooted at a cell up to rotation.
- A003455 Number of nonequivalent dissections of an n-gon by nonintersecting diagonals up to rotation.
- A003456 Number of nonequivalent dissections of an n-gon by nonintersecting diagonals rooted at a cell up to rotation and reflection.
- A005033 Number of nonequivalent dissections of a polygon into n quadrilaterals by nonintersecting diagonals rooted at a cell up to rotation.
- A005035 Number of nonequivalent dissections of a polygon into n quadrilaterals by nonintersecting diagonals rooted at a cell up to rotation and reflection.
- A005037 Number of nonequivalent dissections of a polygon into n pentagons by nonintersecting diagonals rooted at a cell up to rotation.
- A005039 Number of nonequivalent dissections of a polygon into n pentagons by nonintersecting diagonals rooted at a cell up to rotation and reflection.
- A005782 Number of n-gons in cubic curve.
- A007160 Number of diagonal dissections of a convex (n+6)-gon into n regions.
- A007169 Number of Q-graphs rooted at a polygon.

## Entries of the Polyform Index that are dead in the OEIS

- A121286 on PF-Polyhex: Number of catacondensed hexagonal systems with n hexagons.
- A151516 on PF-Unclassified: Duplicate of A003104.

## A-numbers of the Polyform Index with no entry in the oeisdata commit

- A669314 on PF-Non-Euclidean

## Live entries of the Polyform Index outside the graph

The graph reads the pages for squares, triangles, hexagons, cubes and cube faces (PF-Polyomino, PF-Polyomino-Holeyness, PF-Polyomino-Convexity, PF-Polyomino-Tiling, PF-Polyomino-Symmetry, PF-Polyomino-Pseudo, PF-Polyiamond, PF-Polyiamond-Tiling, PF-Polyiamond-Symmetry, PF-Polyhex, PF-Polyhex-Convexity, PF-Polyhex-Tiling, PF-Polyhex-Symmetry, PF-Polyhex-Zero-placement, PF-Polycube, PF-Polycube-Symmetry, PF-Polyominoid). 450 live entries of the Polyform Index are not in the graph, by page:

- PF-Lego: 93
- PF-Non-Euclidean: 102
- PF-Other: 157
- PF-Path: 2
- PF-Polytan: 10
- PF-Unclassified: 12
- PF-n-dimensions: 74
