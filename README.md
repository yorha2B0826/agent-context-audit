# Agent Context Audit

一个用于审计 AI 编程助手上下文的 Codex Skill。它盘点 `AGENTS.md`、Cursor Rules、Skills 和架构规范，找出已由代码覆盖的说明、可以交给工具执行的规则，以及仍需要人工判断的指令。

默认先输出**只读审计报告**，列出文件大小、逐条判断的依据和建议。实施修改或删减需要用户授权。审计会检查文档的实际用途，保留团队仍在使用的入门、运维和其他资料。

## 安装与使用

在 Codex 中安装到全局：

> 用 `$skill-installer` 从 `yorha2B0826/agent-context-audit` 安装 `agent-context-audit`。

也可以克隆仓库，将其中的 `agent-context-audit/` 目录复制到项目的 `.agents/skills/`，供该项目使用。

打开要审计的项目，在 Codex 中调用：

> `$agent-context-audit` 审计当前仓库的 Agent 指令。先给我只读报告，列出每条建议的依据和可执行替代方案。

## 审计怎么做

| 指令类型 | 处理方式 |
| --- | --- |
| 已由代码或工具覆盖 | 引用实际生效的类型、代码或检查，标记重复说明。 |
| 可以自动执行 | 建议用类型、Lint、测试或 CI 表达规则，并写明检查应拦截的具体情况。 |
| 需要判断 | 保留决策所需的背景和取舍，缩短表述。 |

例如，`tsconfig.json` 已启用的严格模式可以作为判断规则是否重复的依据。对于“请求必须携带账户 ID”，可以在 API 边界加入校验，并用测试覆盖缺少 ID 的请求。

[盘点脚本](agent-context-audit/scripts/inventory.py)可单独运行。从本仓库根目录执行以下命令，输出候选文件的路径和实际字节数。自定义指令路径和运行时注入的内容需要另行核查。

```sh
python3 agent-context-audit/scripts/inventory.py /path/to/repo
```

## 可选的 A/B/C 盲测

选择一到两个真实任务，提前定好评分、保留门槛和预算。在相同代码基线上，对比**完整指令**、**仅领域相关指令**和**最简根目录指令**，每个任务在每组独立运行三次。评分时隐藏组别，结合独立裁判和自动化测试，检查额外文本是否有可测量的收益。实验需要可隔离的 Agent 会话和独立评分条件。详见[盲测消融流程](agent-context-audit/references/ablation.md)。

## 灵感来源

本项目受 Lauren（`@poteto`）在 X 上分享的观点和审计提示词启发。她提出用代码、类型和自动化检查表达可执行规则，再用盲测评估剩余文字的价值。[核心观点](https://x.com/poteto/status/2128593148456898836) · [原始审计提示词](https://x.com/poteto/status/2128595523787431957)
