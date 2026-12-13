---
name: project-toolkit
description: "项目整理与恢复、目标拆解、代码维护、Git 变更追踪及 Jupyter Notebook。"
---

# Project Toolkit

- 定目标时明确产物、边界和一项可观察的完成条件。信息已足够就直接执行。
- 代码任务从实际入口、有效配置和相关调用点入手。用最小修改解决当前问题，运行能区分修改前后的验证。沿用项目已有约定。
- Git 项目先核对工作区状态和相关差异。只在需要时查指定路径的历史。保留他人修改，按实验或功能组织提交，简述动机与验证结果。只按授权提交或推送；不默认上传数据集、权重、密钥和运行日志。复现实验优先复用现有配置、版本号和原始指标，避免逐脚本记账。
- 目录整理、缓存审计、恢复归档时用[项目清理](references/project-cleanup.md)。核对目标边界与恢复路径。
- 创建或校验 Notebook 时用[Notebook](references/components/jupyter-notebook/SKILL.md)。按本组件实际安装目录定位 scripts/new_notebook.py 与模板，优先于上游示例中的全局路径，区分教程和实验。
