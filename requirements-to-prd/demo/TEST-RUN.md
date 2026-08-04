# 回归执行记录

## P3-DAILYBILL-01

| 项 | 内容 |
|---|---|
| 输入 | RS-v1.0 + PT-v1.0 |
| 产出 | `expected-prd.md` |
| 门禁 | 两份输入均已确认 |
| 检查 | 版本、ID 映射、范围、验收、冲突和 D3 交接完整 |

负向回归：任一输入为 Draft 时不得标记 P3 可基线；业务规则冲突必须返回 `requirements-specification`。
