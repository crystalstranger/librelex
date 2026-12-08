standup-law/
├── README.md
├── pyproject.toml
├── .env.example
├── .gitignore
├── src/
│   └── standup-law/
│       ├── __init__.py
│       ├── cli.py
│       ├── config.py
│       ├── bootstrap/
│       │   ├── __init__.py
│       │   └── loader.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── project.py
│       │   ├── artifacts.py
│       │   └── session.py
│       ├── doctrine/
│       │   ├── __init__.py
│       │   └── system_files.py
│       ├── ingest/
│       │   ├── __init__.py
│       │   ├── files.py
│       │   ├── normalize.py
│       │   └── inventory.py
│       ├── evidence/
│       │   ├── __init__.py
│       │   ├── chunks.py
│       │   ├── citations.py
│       │   └── packs.py
│       ├── research/
│       │   ├── __init__.py
│       │   ├── retrieve.py
│       │   ├── verify.py
│       │   └── memo.py
│       ├── reasoning/
│       │   ├── __init__.py
│       │   ├── issues.py
│       │   ├── readiness.py
│       │   └── posture.py
│       ├── drafting/
│       │   ├── __init__.py
│       │   ├── outline.py
│       │   └── draft_builder.py
│       ├── storage/
│       │   ├── __init__.py
│       │   ├── json_store.py
│       │   └── sqlite_store.py
│       └── utils/
│           ├── __init__.py
│           ├── paths.py
│           └── text.py
├── projects/
│   └── sample_case/
│       ├── system/
│       │   ├── boot.md
│       │   ├── soul.md
│       │   ├── reasoning.md
│       │   ├── analysis.md
│       │   ├── drafting.md
│       │   ├── verification.md
│       │   ├── evidence.md
│       │   ├── philosophy.md
│       │   ├── PROJECT_STATE.md
│       │   └── TODAY.md
│       ├── docs/
│       ├── normalized/
│       ├── artifacts/
│       └── index/
├── tests/
│   ├── test_loader.py
│   ├── test_ingest.py
│   ├── test_artifacts.py
│   └── test_readiness.py
└── scripts/
    ├── init_project.py
    └── run_session.py
