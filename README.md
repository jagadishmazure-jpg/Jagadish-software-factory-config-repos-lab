# Software Factory Config and Repositories Lab

By Aventure Cloud

Offline, fictional, standard-library-only Python lab. It parses a small,
safe subset of YAML-like factory configuration (maps, lists, scalars) plus
Markdown instruction sections, then registers repository connections with
explicit permissions and an evaluation gate that refuses silent bypass.

## Honest limits
- Local only, nothing deployed, no network, no real repository is contacted.
- The parser supports a documented simple subset only; it is not full YAML.
- Fictional enterprise (NorthHarvest) and fictional repositories only.
- Deployment files in the companion document are shown, not run.

## Run
    python3 -m factory_config.demo
    python3 -m pytest -q
