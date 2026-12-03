SHELTER VOLUNTEERS / OSS-SLU — STRATEGY HANDOFF PACKAGE
PREPARE BY MATHEW for OSS-SLU
December 3, 2026 | Version 1.0

Deliverables
  Product_Strategy.pdf       Dated product strategy, Appendix C section 3.
  Community_Strategy.pdf     Dated community strategy, Appendix C section 4.
  Strategy_Cover_Notes.pdf   Brief cover note for each strategy.
  Matching .docx files       Editable Word copies of the same manuscripts.

Basis
  The previously supplied Product Strategy.pdf and Community Strategy.pdf
  rubrics, plus the user-provided Open Source with SLU Appendix C:
  https://github.com/oss-slu/handbook_tech_lead/blob/main/C.%20Templates.md
  Retrieved template file blob: 10512f3d4da5296947b3e63fd44e644474b98b5c.

  Source review uses verified shelter_volunteers main revision:
  3239cc03f16ca5e65cc1cab6dc910f1ed0a98f0a (November 24, 2026, Chicago).
  https://github.com/oss-slu/shelter_volunteers
  The earlier checkout was November 8; newer main changes in test workflows,
  reminder rendering and publishing were reviewed before synthesis.

Evidence discipline
  The documents separate current code, repository-reported engagement,
  historical sprint metrics, a bounded live PR sample, primary external
  sources and proposed decisions/targets. No interview, attendance outcome,
  production deployment, instructor feedback or client approval is invented.
  Product experiments and baseline collection are proposed, not completed.
  Existing tests were inspected; application tests were not run for this
  documentation-only task. Cover notes explain revisions and limitations.

Updating
  Edit source/product_manuscript.json and source/community_manuscript.json.
  Edit the corresponding source/*_cover_note.json for revision notes.
  From the repository root:

    python3 docs/strategies/source/assemble_manuscripts.py
    python3 docs/strategies/source/build_documents.py --pdf-engine cairo

  Word generation uses Python's standard library. PDFs can be rendered with
  installed LibreOffice or pycairo; explicit Cairo was used in this workspace.
  DOCX/PDF wrapping may differ. Inspect pagination after editing. PDFs contain
  selectable text, with a static opportunity tree also supplied as SVG/PNG.

Reproducible evidence and diagram
    python3 docs/strategies/source/measure_repository.py --repo . --ref 3239cc03f16ca5e65cc1cab6dc910f1ed0a98f0a
    python3 docs/strategies/source/draw_opportunity_tree.py

  The metrics script uses a fixed December 3 cutoff and accepts an explicit
  Git revision. Keep the source revision when reproducing these counts; local
  HEAD may include later commits. Bot-name filtering does not identify people
  or establish unaided authorship. No live API calls are made by this script.
  The diagram script uses Pillow and DejaVu Sans fonts. It does not assert
  measured outcomes. Live PR sample details are in source/live_pr_sample.json.

Before submission and handoff
  Confirm proposed owner commitments, shelter policy, pilot thresholds and
  operational acceptance. Add actual draft feedback and user research when
  available. Publishing repository artifacts does not submit the assignment.
