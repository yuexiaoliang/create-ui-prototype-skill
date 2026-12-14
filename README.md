# create-ui-prototype

用代码制作可交互的 UI 原型和带真实页面截图的流程图，让界面、交互和设计规格保持一致。AI 生图可用于探索视觉方向和制作素材。

## 安装

这份 Skill 遵循 [Agent Skills 公开规范](https://agentskills.io/specification)。可独立使用的内容都在 [skills/create-ui-prototype/](skills/create-ui-prototype/) 中。安装这份 Skill 无需 Python、Node.js 或其他 AI 客户端。

**本地安装**　复制整个 `create-ui-prototype` 文件夹到所用工具的技能目录。下面的路径相对于目标项目根目录。使用多个工具时，支持同一路径的工具可以共用一份。

| 工具与官方说明 | 放好后应看到的文件 |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/create-ui-prototype/SKILL.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)、[Gemini CLI](https://geminicli.com/docs/cli/skills/)、[Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/create-ui-prototype/SKILL.md` |

**上传 ZIP**　对支持文件夹压缩包的工具，例如 [Claude](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)，上传 `create-ui-prototype.zip`。包内第一层是 `create-ui-prototype/`，打开即可看到 `SKILL.md`。从源码获取时，可以直接压缩该文件夹。

**可选命令行安装**　使用 [Skills CLI](https://www.skills.sh/docs/cli) 时，可以在目标项目中运行 `npx skills add ../create-ui-prototype`。把示例路径换成解压后的文件夹路径，按需选择目标工具。

其他工具按各自的安装说明操作。[公开规范未统一安装路径](https://agentskills.io/client-implementation/adding-skills-support)。如果工具没有 Skill 入口，可以把 [SKILL.md](skills/create-ui-prototype/SKILL.md) 的正文作为当前对话的指引使用。

## 试用

加载后，在工具里选择这份 Skill 或直接描述任务。例如可以这样提问。

> 做一个手机端预约原型。我想选择日期和时段，确认预约，看看时段已满时怎么改选。用模拟数据，给我可点击版本和页面流程图。

运行交互、截取页面和核验尺寸取决于工具的实际能力。只有文本输出时，可以获取原型代码，仍需在能运行页面的环境中验证效果。

## 开发与打包

直接编辑 [唯一源码](skills/create-ui-prototype/SKILL.md)。开发检查需要 Python 3.9+ 和 PyYAML。已具备依赖时可跳过第一条命令。

```sh
python3 -m pip install PyYAML
python3 scripts/check.py
python3 scripts/check.py --package
```

最后一条命令会先检查元数据和本地文件链接，再生成 `dist/create-ui-prototype.zip`。只打包 Skill 文件夹内的分发内容。安装了[规范参考校验器](https://agentskills.io/specification#validation)的开发者还可以运行 `skills-ref validate skills/create-ui-prototype` 交叉核对。

[开发约定](AGENTS.md)和[回归用例](evals/README.md)仅供维护时使用。[书醒产品规格](evals/fixtures/shuxing/mvp-spec.md)是测试输入。每轮试跑使用独立的 `runs/<本次名称>/` 目录，长期保留的验收证据可放在 `evals/evidence/`。
