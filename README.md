# create-ui-prototype

用代码制作可交互的 UI 原型和带真实页面截图的流程图，让界面、交互和设计规格保持一致。AI 生图可用于探索视觉方向和制作素材。

## 推荐安装方式 · skills.sh

在目标项目的根目录，用 [skills.sh 的 Skills CLI](https://www.skills.sh/docs/cli) 直接从仓库安装。准备好 Node.js 和 `npx` 后，按源码位置选择一条命令即可，无需下载 ZIP。

**从本地安装**　示例中，本仓库与目标项目放在同一个父目录下。若位置不同，将 `../create-ui-prototype-test` 换成本仓库的实际路径。

```sh
npx skills add ../create-ui-prototype-test --skill create-ui-prototype
```

**从 GitHub 安装**　项目发布到 GitHub 后，将模板中的 `OWNER/REPO` 换成实际的仓库所有者和仓库名。

```sh
npx skills add OWNER/REPO --skill create-ui-prototype
```

如果安装时提示选择 AI 工具，选中你使用的工具。安装后，在该工具的技能列表里查找 `create-ui-prototype`。更多选项见 [Skills CLI 安装命令](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)。

## 其他安装方式

这份 Skill 遵循 [Agent Skills 公开规范](https://agentskills.io/specification)。[安装路径由各工具决定](https://agentskills.io/client-implementation/adding-skills-support)。

**手动复制**　没有 `npx` 时，可以直接复制整个 [create-ui-prototype 文件夹](skills/create-ui-prototype/) 到目标项目的技能目录。支持同一路径的工具可以共用一份。

| 工具与官方说明 | 放好后应看到的文件 |
| --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/create-ui-prototype/SKILL.md` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills)、[Gemini CLI](https://geminicli.com/docs/cli/skills/)、[Codex](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills/create-ui-prototype/SKILL.md` |

**上传或离线传递**　需要向 [Claude 网页端](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) 等工具上传压缩包，或需要离线传递时，可以[按需生成 ZIP](#按需生成-zip)。解压后应看到 `create-ui-prototype/SKILL.md`。

如果工具没有 Skill 入口，可以把 [SKILL.md](skills/create-ui-prototype/SKILL.md) 的正文作为当前对话的指引使用。

## 试用

加载后，在工具里选择这份 Skill，试着提出一个具体需求。

> 做一个手机端预约原型。我想选择日期和时段，确认预约，看看时段已满时怎么改选。用模拟数据，给我可点击版本和页面流程图。

运行交互、截取页面和核验尺寸取决于工具的实际能力。只有文本输出时，可以获取原型代码，仍需在能运行页面的环境中验证效果。

## 日常开发

直接编辑 [Skill 源文件](skills/create-ui-prototype/SKILL.md)。在本仓库根目录运行结构检查。检查脚本需要 Python 3.9+ 和 PyYAML，缺少依赖时可在开发环境中运行 `python3 -m pip install PyYAML`。

```sh
python3 scripts/check.py
```

要确认 CLI 能从仓库发现 `create-ui-prototype`，运行 `npx skills add . --list`。这条命令只列出可用技能。也可使用[规范参考校验器](https://agentskills.io/specification#validation)运行 `skills-ref validate skills/create-ui-prototype`。

[开发约定](AGENTS.md)和[回归用例](evals/README.md)仅供维护时使用。[书醒产品规格](evals/fixtures/shuxing/mvp-spec.md)是测试输入。每轮试跑使用独立的 `runs/<本次名称>/` 目录，长期保留的验收证据可放在 `evals/evidence/`。

## 按需生成 ZIP

日常开发和通过 skills.sh 分发都可以跳过这一步。需要 ZIP 时，在本仓库根目录运行以下命令。

```sh
python3 scripts/check.py --package
```

检查通过后生成 `dist/create-ui-prototype.zip`，只包含 Skill 文件夹内的分发内容。ZIP 留在本地，不提交到 Git。
