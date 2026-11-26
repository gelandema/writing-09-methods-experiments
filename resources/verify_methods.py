#!/usr/bin/env python3
"""方法与实验章节校验脚本（仅标准库）。

对 methods-map.json 做机器校验：
  1) 六要素齐全（steps / setup / parameters / datasets / baselines / reproducibility / limitations）
  2) 步骤（operation + source 合法）
  3) 参数（name / value / source 合法）
  4) 数据集（name / split）
  5) 基线（name / metrics）
  6) 复现清单（code_version + commands 非空）
  7) 限制条件（limitation + failure_scenario）

硬错误退出码 1，仅警告不退出。用于「写得全 / 做得着」的机器可验证证据。

用法:
  python verify_methods.py --map methods-map.json [--out report.json]
"""

import argparse
import json
import sys
from pathlib import Path

STEP_SOURCES = {"config", "log", "code", "author_confirmed", "needs_confirmation"}
PARAM_SOURCES = {"config", "log", "code", "author_confirmed"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--map", required=True)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    data = json.loads(Path(args.map).read_text(encoding="utf-8"))
    errors, warnings = [], []

    for key in ("steps", "setup", "parameters", "datasets", "baselines", "reproducibility", "limitations"):
        if key not in data:
            errors.append(f"missing '{key}'")

    for s in data.get("steps", []):
        sid = s.get("id", "<?>")
        for key in ("id", "operation", "source"):
            if key not in s:
                errors.append(f"step {sid}: missing '{key}'")
        if s.get("source") and s["source"] not in STEP_SOURCES:
            errors.append(f"step {sid}: invalid source '{s['source']}'")

    for p in data.get("parameters", []):
        pid = p.get("name", "<?>")
        for key in ("name", "value", "source"):
            if key not in p:
                errors.append(f"parameter {pid}: missing '{key}'")
        if p.get("source") and p["source"] not in PARAM_SOURCES:
            errors.append(f"parameter {pid}: invalid source '{p['source']}'")

    for d in data.get("datasets", []):
        did = d.get("name", "<?>")
        for key in ("name", "split"):
            if key not in d:
                errors.append(f"dataset {did}: missing '{key}'")

    for b in data.get("baselines", []):
        bid = b.get("name", "<?>")
        for key in ("name", "metrics"):
            if key not in b:
                errors.append(f"baseline {bid}: missing '{key}'")

    repro = data.get("reproducibility", {})
    for key in ("code_version", "commands"):
        if key not in repro:
            errors.append(f"reproducibility missing '{key}'")
    if "commands" in repro and not repro.get("commands"):
        errors.append("reproducibility commands empty")

    for lim in data.get("limitations", []):
        for key in ("limitation", "failure_scenario"):
            if key not in lim:
                errors.append(f"limitation missing '{key}'")

    report = {
        "steps": len(data.get("steps", [])),
        "parameters": len(data.get("parameters", [])),
        "datasets": len(data.get("datasets", [])),
        "baselines": len(data.get("baselines", [])),
        "limitations": len(data.get("limitations", [])),
        "errors": len(errors),
        "warnings": len(warnings),
        "errors_detail": errors,
        "warnings_detail": warnings,
    }
    if args.out:
        Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
