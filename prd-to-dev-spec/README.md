# prd-to-dev-spec

综合已基线需求规格说明书、已确认原型和已基线 PRD，生成可实现、可测试、可追踪的开发规格。

## 档位

- `D1 就绪审计`：识别缺口、冲突和安全范围。
- `D2 范围规格`：定义单功能、模块、API、数据或测试专题。
- `D3 完整规格`：基于三份产品基线形成完整开发就绪包。

D1/D2 可在明确范围内输出草案；D3 不允许用风险接受代替缺失门禁。

```text
FR/BR/NFR/AC
  → PAGE/FLOW/INT/STATE
  → PRD版本/范围
  → MOD/FUNC/API/DATA
  → TC/TASK
```

需求、交互和 PRD 冲突分别返回对应 Owner，不由开发规格静默裁决。默认输出到 `docs/04-开发规格/`，长规格在版本化 `shaping/` 中分批生成并按 manifest 合并；验证位于 `evals/evals.json`。
