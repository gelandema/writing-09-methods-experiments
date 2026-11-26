# 要素抽取指南（element extraction）

从代码、配置、日志、数据说明中抽取方法/实验章节的要素，并给每个要素标来源。**不补造材料里没有的数值。**

## 从配置文件（config）抽取

- 参数名、取值、单位（若有）、作用对象（哪个模块/阶段）。
- 抽取后 `source=config`；正文数值与配置一致。

## 从日志（log）抽取

- 实际运行的参数、随机种子、硬件/环境信息、训练/验证/测试的分界、实际耗时与结果。
- 抽取后 `source=log`；日志与配置冲突时并列标 `conflicting`。

## 从代码（code）抽取

- 步骤的实际执行顺序、数据预处理流程、划分方式、评价指标计算、命令入口。
- 抽取后 `source=code`；代码与日志不一致时以实际运行为准并注明。

## 从数据说明（data description）抽取

- 数据集名称、版本、规模、许可证、划分比例、各子集用途、预处理。
- 抽取后 `source=author_confirmed`（若说明由作者提供）或标 needs_confirmation（版本不明）。

## 从作者确认（author confirmation）

- 材料里没有、但任务说明或作者口述/批注给出的数值，`source=author_confirmed`。
- 完全没有来源的数值 → 列入 `boundary.needs_confirmation`，不写进正文，不臆造。

## 抽取检查

- 每个参数/步骤/数据集/基线都有 `source`；缺来源的标 needs_confirmation。
- 正文中出现的每个数值都能在参数表找到对应行，来源一致；对不上就是「为段落顺畅补出的数值」，记质量问题。
