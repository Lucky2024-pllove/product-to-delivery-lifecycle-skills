# requirements-to-prd

综合已确认的需求规格说明书和已确认原型，生成当前版本的 PRD。

## 档位

- `P1 PRD 就绪审计`：检查输入、冲突和可继续范围。
- `P2 范围 PRD`：编写单功能、单模块或变更 PRD。
- `P3 完整 PRD`：基于两份已确认上游材料建立完整产品基线。

完整 PRD 不允许跳过需求规格或原型确认。P1/P2 的授权快捷工作必须标记为 `Draft` 或有条件就绪。

## 核心追踪

```text
FR/BR/NFR/PFLOW/AC → PAGE/FLOW/INT/STATE → PRD版本与发布范围
```

冲突不得静默裁决：业务定义返回 `requirements-specification`，交互问题返回 `interactive-prototyping`。

默认输出到 `docs/03-产品PRD/`：版本化 PRD、追踪矩阵、开放问题和确认记录。长 PRD 在版本化 `shaping/` 中分批生成并按 manifest 合并。验证规则见 `evals/evals.json`。
