#!/usr/bin/env bash
# Reproduce every run behind the README tables, then build the report.
set -euo pipefail
export TOKENIZERS_PARALLELISM=false
rm -rf runs
rag-audit run --config configs/hybrid.yaml
rag-audit run --config configs/grounding/chunk-premise.yaml
for cfg in configs/chunking/*.yaml; do
  rag-audit run --config "$cfg"
done
rag-audit report runs --out results
