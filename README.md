# 方法与实验章节写作（Methods & Experiments Writing）

把散落的实验材料整理成**可执行、可复现、可复核**的方法与实验章节：六要素齐全，参数值有来源，缺口显式标注交作者确认。

## 能力

- **写得全**：步骤、实验设置、参数、数据集与划分、对照与重复次数、复现与限制六要素齐全。
- **写得准**：参数取值、数据集版本、训练评测条件与配置文件/日志/代码一致，不补造数值。
- **做得着**：每步含输入/操作/输出/条件，复现清单（版本/环境/命令/数据）给全。
- **说得住**：缺口标 needs_confirmation 交作者确认，限制条件落到具体失效场景。

## 文件结构

| 文件 | 说明 |
|-|-|
| `SKILL.md` | 技能本体：硬规则、P0–P9 流水线、步骤/参数/数据/对照/复现/限制规则、异常处置 |
| `resources/methods-schema.json` | methods-map.json 字段字典（JSON Schema） |
| `resources/element-extraction.md` | 从配置/日志/代码/数据说明抽取要素指南 |
| `resources/param-table.md` | 参数表规则与正文对齐 |
| `resources/verify_methods.py` | 章节校验脚本（仅标准库，硬错误退出码 1） |
| `resources/example-methods.json` | 方法章节对照示例（示意输出，已标注） |
| `resources/devlog.md` | 开发记录与边界 |

## 最小调用示例

```bash
python resources/verify_methods.py \
  --map resources/example-methods.json \
  --out verify-report.json
```

校验报告含步骤/参数/数据集/基线/限制数量与错误；硬错误为 0 即通过六要素齐全、步骤/参数来源合法、复现清单与限制条件检查。

## 适用范围与限制

适用：期刊论文、学位论文、基金申请、技术报告的方法与实验章节补写、改写、参数对齐、可复现性梳理。
限制：数值正确性以实际材料为准，脚本只做形式/一致性检查；材料缺失标 needs_confirmation，不臆造。

> 本仓库为「写作09｜方法与实验章节写作」挑战提交作品。
