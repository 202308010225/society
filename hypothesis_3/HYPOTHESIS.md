# Hypothesis

## Description

在其他条件相同的公共物品博弈中，将公共池收益倍率从 1.6 提高到 2.0，会提高智能体的合作程度。合作程度以智能体贡献额占每轮初始金币的比例衡量，并记录各轮个人贡献和总贡献。

## Rationale

本假设是探索性试验的待检验预期：更高的公共池收益倍率提高贡献转化为集体回报的幅度，可能提高贡献意愿。本轮尚未补充文献依据，且每个条件仅配置一次运行；结果只用于探索，不作为确认性结论。

## Experiment Groups

### Group 1: control

**Type:** control

**Description:** 公共池收益倍率为 1.6。

**Agent Selection Criteria:** 4 个 `PublicGoodsAgent`，每人每轮初始金币 20，共 10 轮；使用 `PublicGoodsEnv`。

### Group 2: treatment

**Type:** treatment

**Description:** 公共池收益倍率为 2.0。

**Agent Selection Criteria:** 4 个 `PublicGoodsAgent`，每人每轮初始金币 20，共 10 轮；使用 `PublicGoodsEnv`。除倍率外与对照组相同。

## Exploratory Status

本设计尚未补充文献依据，每个倍率仅配置一个实验，未包含重复实验；暂不据此估计随机波动或作统计推断。后续应补充文献依据，并为每个倍率增加重复运行。
