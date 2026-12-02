# Upstream provenance

- Repository: https://github.com/docker/skills
- Skill path: `skills/docker-build-strategies/`
- Pinned commit: `c61254bbc09319a9e5832edb36596d313e82e9ac`
- Source URL: https://github.com/docker/skills/tree/c61254bbc09319a9e5832edb36596d313e82e9ac/skills/docker-build-strategies
- License: Apache-2.0; complete repository notice retained in `LICENSE.txt`.
- Adaptation: retained the skill, language references, verification runbook, eval, and Dockerfile assets. Excluded the shell verification script and implicit-invocation/provider metadata. Added explicit user authorization and build-context review gates, replaced `ssh-keyscan` trust assumptions with pinned host keys verified against independently authenticated fingerprints, removed universal image-size/layer-count thresholds, and routed related-skill links to the Hub's available cloud-devops skill.
- Review: static text, YAML, shell helper, eval, and assets were inspected; the shell helper was not copied or run. Docker build/runtime execution is not verified.
