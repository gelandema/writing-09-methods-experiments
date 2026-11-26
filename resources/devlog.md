# 开发记录（devlog）

## 目标
为「写作09｜方法与实验章节写作」制作可被 Agent 调用的 Skill：把散落实验材料整理成可执行、可复现的方法与实验章节，参数值有来源，缺口交作者确认。

## 设计决策

1. **四维对齐**：写得全（六要素齐全）、写得准（参数来自配置/日志/代码，不补造）、做得着（步骤含输入/操作/输出/条件 + 复现清单）、说得住（缺口标 needs_confirmation，限制落失效场景）。

2. **要素抽取**：`element-extraction.md` 定义从 config/log/code/数据说明/作者确认抽取要素并标来源，避免「填空式模板」而是「抽取—对齐—追问」。

3. **参数表**：`param-table.md` 定义 name/value/unit/scope/source 字段与正文—表格对齐规则。

4. **机器校验**：`verify_methods.py` 做六要素齐全、步骤/参数来源合法、复现清单、限制条件检查，硬错误退出码 1。

5. **结构化对照表**：`methods-map.json` 记录 steps/setup/parameters/datasets/baselines/reproducibility/limitations/boundary。

## 自测

- 用 3 步骤、3 参数、1 数据集、1 基线、复现清单、1 限制构建示例。
- `verify_methods.py` 对示例跑通（见提交时的自测报告）。

## 边界与限制

- 本 Skill 负责章节要素抽取、对齐与缺口追问的规则；章节文字质量由执行模型按规则产出。
- 校验脚本只做形式/一致性检查，不替代对数值正确性的最终确认。
- 脚本仅标准库，无外部依赖。
