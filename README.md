# create-ui-prototype

用代码制作可交互的 UI 原型和带真实页面截图的流程图，让界面、交互和设计规格保持一致。AI 生图可用于探索视觉方向和制作素材。

## 推荐安装方式 · skills.sh

在目标项目的根目录，用 [skills.sh 的 Skills CLI](https://www.skills.sh/docs/cli) 直接从仓库安装。准备好 Node.js 和 `npx` 后，按源码位置选择一条命令即可，无需下载 ZIP。

**从本地安装**　示例中，本仓库与目标项目放在同一个父目录下。若位置不同，将 `../create-ui-prototype-test` 换成本仓库的实际路径。

```sh
npx skills add ../create-ui-prototype-test --skill create-ui-prototype
```

**从 GitHub 安装**

```sh
npx skills add yuexiaoliang/create-ui-prototype-skill --skill create-ui-prototype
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

复制或上传时保留整个文件夹，包括 [references 目录](skills/create-ui-prototype/references/)。如果工具没有 Skill 入口，可将 [SKILL.md](skills/create-ui-prototype/SKILL.md) 和该目录内的两份指南一起提供给助手。

## 试用

加载后，在工具里选择这份 Skill，试着提出一个具体需求。

> 做一个手机端预约原型。我想选择日期和时段，确认预约，看看时段已满时怎么改选。用模拟数据。

开工前，助手会把核心流程、展示方式和主题配色放在一起和你确认。你可以看带截图的页面流程图、试用可交互原型，或两者都要。助手会根据用途推荐一种方式和一套具体配色，说明理由。已经指定的部分不再重复问。

比如上面的预约任务，重点是体验时段已满后怎么改选，适合先做可交互原型。可以用深青色（`#0F766E`）突出可选时段，搭配浅灰白背景（`#F8FAFC`）和深灰正文（`#1E293B`）。你可以说“都按推荐”，也可以说“我只看流程图，换成暖色”。

助手先用选定的配色建立基础样式和组件，再做第一张页面，问你是否需要调整。比如你说“把可选时段放到提示下面”，就会先看到改稿。等你认可后，才会继续做其余部分。

在“UI 规范”里可以查看色样、排版、布局和通用组件。例如，你能对比选项的选中和禁用状态。预约时段的排列方式标在具体页面上，满额后的改选过程则通过原型或流程图展示。

首张预览和最终交付前，助手会从视觉、状态、内容、布局、交互和一致性六个维度走查实际界面。检查项随组件和场景变化。比如预约时段刚好满额时，要看原选择是否仍然清楚、改选入口能否操作、最终确认的时间是否跟着更新。发现问题后按原条件复测。走查不增加用户确认步骤。

想一次拿到成品，可以说“流程和样式都由你定，一次做完”。已有定稿，只改按钮文案等局部细节时，会直接修改。

运行交互、截取页面和核验尺寸取决于工具的实际能力。只有文本输出时，可以获取原型代码，仍需在能运行页面的环境中验证效果。

## 日常开发

在 [SKILL.md](skills/create-ui-prototype/SKILL.md) 维护制作流程。[基础 UI 规范指南](skills/create-ui-prototype/references/ui-guidelines.md) 说明通用规则的展示与复用，[UI 细节走查指南](skills/create-ui-prototype/references/ui-review.md) 说明如何推导检查项、验证和复测。在本仓库根目录运行结构检查。检查脚本需要 Python 3.9+ 和 PyYAML，缺少依赖时可在开发环境中运行 `python3 -m pip install PyYAML`。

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

## 许可证

本项目采用 [MIT 许可证](LICENSE)。
