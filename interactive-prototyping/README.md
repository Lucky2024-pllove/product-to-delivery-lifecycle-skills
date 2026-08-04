# interactive-prototyping

根据已确认需求规格说明书生成可点击、可验证的交互原型，并输出供 PRD 综合的确认交接。

## 档位

- `L1 线框`：信息架构和页面范围。
- `L2 交互`：流程、状态和反馈。
- `L3 高保真`：目标体验和完整交互验证。

原始未确认需求只能生成探索性 `Draft`。标准原型基线必须引用需求 `FR/AC/PFLOW`，建立 `PAGE/FLOW/CMP/INT/STATE`，并标记 `可进入 PRD`、`有条件进入 PRD` 或 `不可进入 PRD`。

如果原型发现业务范围、规则、NFR 或验收变化，返回 `requirements-specification` 修订并重新确认；确认后的原型交给 `requirements-to-prd`。

默认输出到 `docs/02-交互原型/`。交互式自包含 HTML 是主产物，引导、交接、验证和确认使用 Markdown。长原型先生成 Blueprint 与分片，再用 `scripts/assemble_html_prototype.py` 组装；HTML 使用 `scripts/validate_prototype.py` 和浏览器冒烟校验，L3 还必须通过 `references/high-fidelity-quality-gate.md`。
