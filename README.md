# super-ppt-skill

企业技术 PPT 生成技能，供 AI Agent 使用。

## 特性

- 7 步人类设计师工作流：内容先行，风格后置
- 双内置主题：`enterprise-heavy`（正式汇报）/ `ai-consulting-clean`（技术评审）
- 原生可编辑 PPTX 形状（架构图、流程图、泳道、表格、风险矩阵）
- 集成 [arch-diag-skill](https://github.com/junchenghuo/arch-diag-skill) 处理复杂架构图
- 自动校验 + 视觉 QA 管线

## 工作流概览

```
Step 1  分析源内容 → 提取素材块
Step 2  构建故事线 → 章节 + 每页 takeaway
Step 3  分配页型   → 匹配图表类型
Step 4  选择风格   → 主题决策树
Step 5  生成 PPTX  → python-pptx 原生形状
Step 6  校验       → validate_pptx.py
Step 7  视觉 QA    → 缩略图检查
```

## 目录结构

```
super-ppt-skill/
├── SKILL.md                     # 技能主说明（中文）
├── README.md
├── references/
│   ├── storyline-planning.md    # 大纲方法论
│   ├── slide-types.md           # 页型目录
│   ├── design-system.md         # 主题规范 + 时序规则
│   ├── quality-checklist.md     # 质量红线
│   ├── technical-diagrams.md    # 图表模式
│   └── arch-diag-integration.md # 架构图集成（Mode A/B）
├── scripts/
│   ├── validate_pptx.py         # PPTX 校验
│   ├── analyze_pptx_style.py    # 参考模板风格抽取
│   ├── quick_outline.py         # PPTX 内容快览
│   └── register_arch_asset.py   # 架构图资产注册
└── assets/
    └── themes/                  # 主题 JSON
```

## 环境要求

- Python 3.9+
- `python-pptx` >= 1.0
- macOS `qlmanage`（可选，用于预览缩略图）

## License

MIT
