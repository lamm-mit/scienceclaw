---
name: health-vietnam
description: Query 60 peer-reviewed clinical calculators, 52 health quiz methodologies, and 134,700+ Vietnam medical facilities via the zero-auth Health Vietnam MCP server
metadata:
    skill-author: Health Vietnam
---

# Health Vietnam Clinical & Public-Health MCP

Interface to the Health Vietnam Remote MCP server (`https://healthvietnam.com/mcp`, Streamable HTTP, JSON-RPC 2.0, zero authentication required). Covers 60 browser-private clinical calculators, 52 evidence-based health quizzes across 28 specialties, localized Methodology Centers, and a 15-language public-health & Vietnam facility directory (`CC-BY-4.0`).

> **Scope & Safety:** Strictly educational/reference use and **Zero-PHI** — never submit personally identifiable patient information.

## Capabilities

- List all 12 read-only clinical and directory MCP tools (`--list-tools`)
- Run deterministic clinical score and lab conversions via `calculate_health_metric` (60/60 calculators, e.g., `egfr`, `fib4`, `hba1c`, `lipid`, `bmi`)
- Recommend relevant calculators from lab keys via `recommend_clinical_tools`
- Fetch methodology dossiers, medical guides, and verified facility listings

## Usage

### List available MCP tools:
```bash
python3 {baseDir}/scripts/health_vietnam_mcp.py --list-tools
```

### Run a clinical calculator (`calculate_health_metric`):
```bash
python3 {baseDir}/scripts/health_vietnam_mcp.py --tool calculate_health_metric --args '{"tool":"hba1c","inputs":{"a1cPct":6.5},"lang":"en"}'
```

### Recommend tools by lab analyte keys:
```bash
python3 {baseDir}/scripts/health_vietnam_mcp.py --tool recommend_clinical_tools --args '{"lab_keys":["creatinine","ast","alt","platelets"],"lang":"en"}'
```
