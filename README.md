# create-ui-prototype

用代码制作可交互的 UI 原型和带页面截图的流程图，让界面、交互和设计规格保持一致。AI 生图用于探索视觉方向和制作素材。

## 从哪里开始

| 要做的事 | 入口 |
| --- | --- |
| 修改 Skill 的触发条件、制作流程或交付要求 | [SKILL.md](.agents/skills/create-ui-prototype/SKILL.md) |
| 检查项目结构和引用 | [scripts/check.py](scripts/check.py) |
| 用相同需求对比修改前后的表现 | [回归用例](evals/README.md) |
| 查阅「书醒」的原始产品需求 | [书醒 MVP 规格](evals/fixtures/shuxing/mvp-spec.md) |
| 了解分支和维护约定 | [AGENTS.md](AGENTS.md) |

项目直接使用 `.agents/skills/create-ui-prototype/` 中的源码。修改后可以在本项目的新会话里试用 `$create-ui-prototype`，无需另外安装一份。分发时只取这个目录，测试资料和开发工具留在仓库中。

## 验证一次改动

在项目根目录运行以下命令。检查脚本使用 Python 3.9+、PyYAML 和本机 Codex 的 `skill-creator` 校验器。

```sh
python3 scripts/check.py
```

命令会检查 Skill 元数据、目录名和 Markdown 本地文件链接。要验证交互或画面，按用例实际操作原型。每轮试跑使用独立的 `runs/<本次名称>/` 目录，方便对比。需要随代码长期保留的验收证据可放进 `evals/evidence/`。
