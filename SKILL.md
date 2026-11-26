---
name: weekly-skill
description: "把散落的实验记录整理成可执行、可复现的方法与实验章节：把多步操作拆成有序的步骤序列（每步写输入/操作/输出/判断条件），分开描述训练/验证/测试流程并写清硬件、软件、环境、随机种子与重复次数，生成带名称/取值/单位/作用对象/来源（配置文件、日志、代码或作者确认）的参数表并与正文对齐，说明数据集版本/规模/预处理/划分/用途与基线对象/版本/同预算对照/指标，给出复现清单并把限制条件落到具体失效场景。缺口与不确定处显式标 needs_confirmation 交作者确认，不补造数值。输出可编辑章节 + methods-map 对照表 + 含 case_id 与全部 output_contract 字段的 result.json。触发词：方法章节、实验章节、方法步骤、实验设置、参数、参数表、数据集、划分、对照实验、基线、可复现性、限制条件、methods、experiments、reproducibility、写作；当任务要求整理实验步骤、补写参数、核对配置与正文、写复现清单或限制条件时也应激活。"
---

# 方法与实验章节写作（Methods & Experiments Writing）

把散落的实验材料整理成**可执行、可复现、可复核**的方法与实验章节：六要素（步骤、实验设置、参数、数据集、对照、复现与限制）齐全，参数值有来源，缺口显式标注交作者确认。

## 0. 用途与适用条件

适用：期刊论文、学位论文、基金申请、技术报告的方法与实验章节补写、改写、参数对齐、可复现性梳理。
不适用或需降级：材料缺失、配置冲突或无法读取（按 §8 异常处置，输出 partial/unable 并说明）。

**输入**：`/input/case.json`（案例元信息，可能含 output_contract）、`/input/task.md`（任务要求：体裁、目标期刊、要写哪些部分）、实验材料（实验记录、配置文件、日志、代码、数据说明、图表，位于 /input 或 task.md 指明位置）。
**输出**：最终产物写 `/app/output/`，中间产物写 `/app/work/`。
**预算**：约 64 次模型请求、900 秒、单次回复 16384 token。任何阶段超时都先落盘诚实部分成果。

## 1. 六条硬规则（任何阶段不得违反）

1. **写得全**：关键步骤、实验设置、参数、数据集与划分、对照与重复次数都写到，不留「能读通但复现不了」的主干。
2. **写得准**：参数取值、数据集版本与划分、训练评测条件必须与配置文件、日志、代码一致；**禁止为段落顺畅而补出数值**。
3. **做得着**：读者能按步骤与参数复做实验；版本、环境、随机种子、命令给全。
4. **说得住**：材料缺口与不确定处显式标 `needs_confirmation` 交作者确认；限制条件指向具体失效场景，不写套话。
5. **来源可溯**：每个参数/设置标 `source`（config/log/code/author_confirmed）；正文数值与表格对齐，可逐条回溯。
6. **不新增事实**：不补造材料外数值、软件状态或科学数据。

## 2. 执行流水线

**P0 读任务（1–2 次调用）**：读 `/input/case.json` 与 `/input/task.md`，记录 case_id、体裁、目标期刊、要写的部分；提取 output_contract 写入 `/app/work/contract.md`。

**P1 读材料（1–2 次调用）**：盘点实验记录、配置文件、日志、代码、数据说明、图表；识别哪些要素可从材料直接取得、哪些缺失。写入 `/app/work/materials.md`。

**P2 要素抽取（按材料类型）**：按 `resources/element-extraction.md` 从配置/日志/代码/数据说明抽取步骤、参数、数据集、基线、种子、命令。落 `/app/work/elements.jsonl`。

**P3 步骤整理（1–2 次调用）**：把零散记录整理成有序、可执行的步骤序列，每步写 `input / operation / output / condition`，不把多步压成一句。落 `/app/work/steps.jsonl`。

**P4 实验设置与参数（1–2 次调用）**：分开训练/验证/测试流程；生成参数表（名称/取值/单位/作用对象/来源），正文数值与表格对齐。落 `/app/work/params.md`。

**P5 数据集与对照（1 次调用）**：数据集（版本/规模/预处理/划分/用途）、基线（对象/版本/同预算/指标/统计方式）。落 `/app/work/data-baseline.md`。

**P6 复现与限制（1 次调用）**：复现清单（代码版本/环境/命令/数据获取）；限制条件落到具体失效场景与适用范围。

**P7 缺口追问（1 次调用）**：把缺失、冲突、无来源的数值列入 `needs_confirmation`，不臆造。

**P8 组装（1–2 次调用）**：生成可编辑 `methods.md`、`methods-map.json`。

**P9 校验**：运行 `python resources/verify_methods.py --map /app/output/methods-map.json --out /app/work/verify-report.json`，按报告修正后重跑直至硬错误清零；生成 `result.json`（含 output_contract 全部字段 + case_id）。

## 3. 方法步骤（写得全、做得着）

- 每步写 `input`（输入）、`operation`（操作）、`output`（输出）、`condition`（判断/条件），避免把多步压成一句。
- 步骤按执行顺序排列；分支/循环步骤写清条件。
- 每步标 `source`（来自哪份材料）；无来源的步骤标 needs_confirmation。

## 4. 实验设置与参数（写得准）

`resources/param-table.md` 定义参数表规则：

- 参数表字段：`name / value / unit / scope（作用对象）/ source（config|log|code|author_confirmed）`。
- **正文与表格对齐**：正文出现的每个数值都能在参数表找到对应行，来源一致。
- **不补数值**：材料里没有的取值标 needs_confirmation，不用「合理推测」补上。
- 硬件/软件/环境/随机种子/重复次数单独成块，不与其他条件串台。

## 5. 数据集与对照（写得准、做得着）

- 数据集：`name / version / size / preprocessing / split（划分比例与随机方式）/ purpose（各子集用途）`。
- 对照实验：基线 `name / version`、是否同预算、评价指标、统计方式（均值±SD、显著性检验）；使「与基线比较」成为可比结论，不是断言。

## 6. 复现与限制（说得住）

- 复现清单：代码版本、环境、安装命令、运行命令、数据获取方式、随机种子。
- 限制条件：每条写 `limitation` + `failure_scenario`（具体失效场景）+ `scope`（适用范围），不写「未来工作」式套话。

## 7. 输出契约（读得懂）

**methods-map.json**（机器读，schema 见 `resources/methods-schema.json`）：

```json
{
  "case_id": "…",
  "steps": [{"id":"s-01","input":"…","operation":"…","output":"…","condition":"…","source":"…"}],
  "setup": {"hardware":"…","software":"…","environment":"…","random_seed":"…","repetitions":"…"},
  "parameters": [{"name":"…","value":"…","unit":"…","scope":"…","source":"config"}],
  "datasets": [{"name":"…","version":"…","size":"…","preprocessing":"…","split":"…","purpose":"…"}],
  "baselines": [{"name":"…","version":"…","same_budget":true,"metrics":"…","statistics":"…"}],
  "reproducibility": {"code_version":"…","environment":"…","commands":["…"],"data_access":"…"},
  "limitations": [{"limitation":"…","failure_scenario":"…","scope":"…"}],
  "boundary": {"needs_confirmation":["…"],"missing":["…"],"conflicting":["…"]},
  "run_status": "success"
}
```

**methods.md**：可编辑方法与实验章节。**result.json**：含 output_contract 全部字段 + case_id + 标准封装。

## 8. 异常处置

| 情况 | 处置 |
|-|-|
| 材料缺失/无配置无日志 | 可写的写，缺数值标 needs_confirmation，不臆造 |
| 配置与日志冲突 | 标 conflicting，两者并列交作者确认 |
| 参数无来源 | 标 author_confirmed 或 needs_confirmation |
| 数据集版本不明 | 标 needs_confirmation，不猜版本 |
| 权限不足读不到代码 | 标 missing，说明原因 |
| 重复运行 | 幂等：同一材料产出等价结构 |

## 9. 自查清单

提交前确认：六要素（步骤/设置/参数/数据集/对照/复现限制）齐全；参数值有来源且正文与表格对齐；每步含 input/operation/output/condition；复现清单完整；限制落到失效场景；缺口标 needs_confirmation；`verify_methods.py` 硬错误为 0；result.json 覆盖 output_contract 全部字段与 case_id；示例输出已标注为示例。
