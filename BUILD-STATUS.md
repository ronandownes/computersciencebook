# First teaching edition: build status

Verified on 2 December 2026 using PreTeXt CLI 2.57.0.

## Content

- 15 teaching chapters; approximately 12,709 words including examples and code.
- 24 worked examples and 52 practice exercises, with feedback/solutions.
- All 59 numbered current-specification outcomes have sourced wording and links to teaching and practice.
- The 52 September 2027 outcomes are a separate transition reference. The current teaching links are not represented as a verified mapping to the new specification.
- Nine visual glossary cards and four explanatory graphics support reading.
- The authoring and accessibility policy is recorded in [AUTHORING.md](AUTHORING.md).

## Verification

- Native Salve schema validation passed with no schema errors and no validation-plus messages.
- Native HTML build passed. The assembled site has 139 HTML pages including the landing. All checked local HTML file links resolve.
- All 137 reader pages with a masthead have Book cover, All books and All resources navigation. All books points to the main collection's `#books` section.
- Native PDF build passed: 83 A4 pages, 11pt body text and 22mm margins. The cover is included through the native publication target.
- Every PDF page was rendered and reviewed. Selected code, diagram and supported-practice pages were inspected at larger size. No text blocks extend beyond page boundaries; the native print log has no overfull-box warnings.
- 344 unique identifiers; all native source cross-references and external image paths resolve. Stored JSON outcome wording matches its PreTeXt transcription.
- All 12 executable example test groups passed. The 19 embedded Python blocks parsed successfully. Tests cover boundary inputs, searches, sorting, recursion, statistics, queue results, simultaneous agent updates and the SQLite website's database queries and generated page.
- The PDF in `downloads/` matches the copy in `output/site/downloads/` byte for byte.
- `output/site/downloads/examples.zip` contains the six Python files and their README; ZIP integrity passed.

## Publication files

- Complete static site: `output/site/`.
- Committed PDF download: `downloads/well-connected-computer-science.pdf` (2,479,997 bytes).
- PDF SHA-256: `907460b6570b5299f747e4ad0b9632ff01951cadacdbff71529d58d06d9e10df`.
- Build, content, validation and PDF reports: `output/build-reports/` (derived local output).
- Reproducible Windows entry point: `scripts/build.ps1`. It checks content and examples, prepares the cover, builds the requested targets, updates the PDF download after a successful print build and packages the web site. It displays the report and copies it with `Set-Clipboard`.
- GitHub Actions publishes `output/site/` after source checks and a native HTML build. A committed, verified PDF keeps ordinary web deployment independent of a TeX installation.

## Limits and classroom use

Coverage describes the book's material, not proof of student mastery. Ordinary/Higher Level distinctions must be checked against the official specification's typography and companion content. The first teaching edition does not claim a separately verified level-specific pathway.

The micro:bit source and its expected traces are supplied, but no physical device was available for hardware observations. Those measurements, and user testing of students' adapted websites, remain classroom activities. The local example website is a learning server on the same computer, not a deployed multi-user service. Assessed coursework must follow the relevant official brief.
