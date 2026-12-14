# create-ui-prototype 开发约定

本项目用于开发、测试和迭代 `create-ui-prototype` Skill。初版完成前，直接在 `main` 分支开发和提交。初版完成后，再考虑为后续迭代创建分支。

## 修改范围

- 按 [Agent Skills 公开规范](https://agentskills.io/specification) 维护 [Skill 源文件](skills/create-ui-prototype/SKILL.md)。`skills/create-ui-prototype/` 是唯一源码，整个文件夹应能脱离仓库独立使用。
- 用能力描述任务，如渲染页面、截取画面。具体 AI 工具的安装路径、调用语法和配置只写在项目说明中。工具专用入口可以在本地指向源码，分发包不依赖这些入口。
- 只把使用 Skill 时需要的资源放进 Skill 目录，使用相对路径引用。开发工具放在仓库根目录的 `scripts/`，测试用例和输入资料放在 `evals/`。
- 「书醒」是测试案例。仅在指定案例中使用它的产品规格，避免将移动端、听书等特定需求写成通用规则。
- 讨论或修改 Skill 时，按本次任务处理。只有在制作原型或实际试跑用例时才生成原型。

## 安装与分发

- 以 [skills.sh 的 Skills CLI](https://www.skills.sh/docs/cli) 为首选安装方式，从仓库直接安装。维护 [README](README.md) 时优先展示 `npx skills add` 命令。保留手动复制方式，Skill 本身独立于安装工具。
- 本地验证使用本仓库路径。发布到 GitHub 后，用实际仓库地址替换 README 中的 `OWNER/REPO`，再从远端验证安装。
- ZIP 仅在用户要求、工具需要上传或离线交付时生成。届时运行 `python3 scripts/check.py --package`，验证解压后的文件夹可独立使用。`dist/` 下的产物不提交到 Git。

## 迭代收尾

日常运行 `python3 scripts/check.py`，默认不打包。改动影响安装或技能发现时，在仓库根目录运行 `npx skills add . --list`，并按[安装检查](evals/README.md#独立安装检查)在临时项目中验证。改动影响原型行为时，复测相关用例。分别说明结构检查、安装验证和实际试跑的结果。

检查缓存、构建产物、候选安装包和测试副本。清理已被替代或失效且可重新生成的内容，保留仍在使用的产物、复测或回滚所需的版本、验收证据和不可重建的数据。
