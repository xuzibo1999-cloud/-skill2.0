# Skill 完整加载与防伪验证

> 文件名保留 Skill加载验证 仅为 v1 兼容；使用者无需记编号。功能名称是“Skill 完整加载与防伪验证”。

## 新会话 完整加载

以 `MANIFEST.yaml` 为唯一清单来源，必须读取：

- MANIFEST、SKILL、VERSION；
- MANIFEST.yaml 列出的全部 core；
- MANIFEST.yaml 列出的全部 protocols，包括 `执行完整性.md` 与 `规则重同步.md`；
- 全部 templates；
- 必需语料；
- execution evidence / 回归检查 相关 checks；
- 匹配项目时加载对应 项目配置；
- 对 `emoji_dialogue_full_source.md` 至少读取 标准回归范围，需要案例全文复盘时加载全文。

以后新增协议不得再依赖“冻结解冻与版本管理–PXX 数到哪里”的方式发现，必须由 MANIFEST 显式列出。

## 输出 `Skill加载报告`

必须包含：
- Skill name/version；
- 核心规则 loaded count；
- 协议 loaded count；
- Template loaded count；
- Check loaded state；
- Corpus states；
- Rule-state ledger state；
- Construct-level rule check；
- Vertical evidence bridge check；
- 执行完整性 loaded state；
- 规则重同步 loaded state；
- 项目配置 state；
- 标准拒绝→采纳 case；
- Ready mode。

模板见 `模板/Skill加载报告.md`。

## 完整加载防伪条件

准确给出至少一个 corpus conversion：
1. 研究1=w>0 / 研究2=Δw / 研究3=Δs → REJECTED；accepted ceiling = relative behavioral effect/context dependence；或
2. “进入判断” → “影响判断”；或
3. “更加一致/匹配” → “在内容上直接对应”；或
4. 研究3 假对称 → expressive 单侧优势 + assertive n.s. 原样保留。

同时必须说明：
- 宏观/中观/微观 禁止跨级；
- 相邻构念证据必须通过升维—降维；
- `已验证` 必须有当前轮执行证据，不能自我声明。

如果不能完成：`加载不完整`。

## Same-session

已经完整加载后可报告 `会话已验证`，不必每轮重读全部 corpus，但不能把上一轮的执行状态复制为本轮 已验证。

每轮论文任务必须执行：
- 有效规则账本 recovery；
- 需要时 规则重同步；
- 当前任务路由；
- 执行完整性 所要求的门控与审计。

## 禁止

- 用“我已经理解全部要求”替代可验证 report；
- 把当前会话中的临时候选规则写成永久 Skill，除非状态为 已采纳/已锁定；
- 用上一轮 已验证 自动授权本轮；
- 在正文违反 学术行文审计、APA7与引文绑定、章节契约、项目配置 或 硬门控 时仍报告 已验证。
