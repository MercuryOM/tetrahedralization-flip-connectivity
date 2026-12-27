# Sources and status

MercuryOM is the proposed attribution for these drafts.

## Mathematical context

* [TOPP problem 28](https://topp.openproblem.net/p28) motivates the connectivity question. The [overview](README.md) specifies the model and quantifiers used here.
* [Khoury, arXiv:2609.14797v2](https://arxiv.org/abs/2609.14797v2) is the starting point for the bounded argument, particularly the radial link, strict lifting and placing methods. See [the bounded proof](ten/proof.md) for the precise references and the additional enumerations.
* [Pournin and Liebling](https://doi.org/10.1016/j.comgeo.2006.07.001) provide context for paths between regular triangulations. The prescribed-edge result concerns the full space of triangulations subject to those edge constraints.
* [Hang Si, WIAS Preprint 2554](https://wias-berlin.de/preprint/2554/wias_preprints_2554.pdf), especially Theorem 16, provides context for directed flips and the obstruction used in the radial argument. [Santos's survey](https://arxiv.org/abs/math/0601746) discusses the classical Schönhardt obstruction. No novelty is claimed for the twisted-prism motif.

These references identify background and prior work. The package does not include the papers, external catalogues, solvers or their source code. The list is selective and carries no assurance of priority.

## How the material was assembled

The bounded manuscript and its mesh records, path suggestions, enumerator and sign checker come from an earlier bounded draft of this project. Its direct distance calculations and later classifications are outside this version. The optional path generator reuses the sign engine. Regeneration checks sufficiency of fresh proposals and shares implementation assumptions.

The octahedron manuscript combines a directed trace of missing segments with a comparison of terminals and a matching argument. The two other manuscripts share a geometric transfer argument. The prescribed-edge checker uses the construction's integer examples. For eleven points, route searches and SAT proof production preceded a separate implementation of the clause reconstruction and unit-propagation checks. The distributed proof files retain the additions. Deletion hints were removed. No discovery program or SAT solver is required for replay.

AI assistants developed proof arguments, wrote code, searched for routes and examples, generated and checked certificates, performed further internal reviews, and prepared the English drafts. The checks reuse parts of the original reasoning and data. They are internal technical checks. There has been no external peer review or formal proof verification. The geometric reductions, the correspondence with the code and the execution environment all remain part of the trust assumptions.
