---
version: alpha
name: app_templates 设计基线
description: 514 个中国企业长尾软件的共享设计约定。遵循 Google DESIGN.md 格式（https://github.com/google-labs-code/design.md）。
---

# app_templates 设计基线

本文件是全库 514 个 PRD 的共享设计约定，采用 [DESIGN.md](https://github.com/google-labs-code/design.md) 格式：YAML 设计令牌给 Agent 精确值，Markdown 说明告诉 Agent 这些值为什么存在、如何应用。规范原文见 [reference/design-md-spec.md](reference/design-md-spec.md)。

## 设计哲学

1. **每个产品有自己的视觉身份**：每个行业领域有专属主色（`colors.primary`），取自该领域的气质（教育深蓝、医疗青、政务红、制造岩灰……）。PRD 中的 `primary` 不得替换为其他领域的色值。
2. **同类界面有共享的骨架**：514 个系统归约为 7 类界面原型，每类一份完整设计系统（见下）。PRD 中的令牌从所属原型继承，只允许按领域换主色。
3. **密度服务于中国企业用户**：后台类界面以 14px 正文、8px 间距网格保证一屏信息量；面向公众与老人的界面则放大字号、减少步骤。
4. **浅色优先，深色按需**：只有大屏、长时间监控、弱光现场作业使用深色主题。

## 七类界面原型

| 原型 | 文件 | 适用 |
|---|---|---|
| 企业管理后台 | [design/admin.md](design/admin.md) | 台账、审批、资产管理等内部系统（默认） |
| 移动 H5 应用 | [design/mobile.md](design/mobile.md) | 打卡、填报、扫码、家长/员工端 |
| 内容门户 | [design/portal.md](design/portal.md) | 院系门户、公示墙、集市、溯源页 |
| 数据看板与大屏 | [design/dashboard.md](design/dashboard.md) | BI 看板、车间大屏、实时监控 |
| 预约与日历 | [design/booking.md](design/booking.md) | 场馆/仪器/月台预约、排班、档期 |
| 表单与测评 | [design/form.md](design/form.md) | 问卷、考试、评分、报名 |
| 知识库与文档 | [design/knowledge.md](design/knowledge.md) | SOP、知识库、文档中心 |

## 共享令牌约定

以下约定在所有原型中一致，PRD 不再重复声明：

```yaml
typography:
  body-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
  code-sm:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, monospace"
spacing:
  unit: 8px
rounded:
  sm: 4px
motion:
  state-change:
    duration: 100ms
    delay: 0ms
    timingFunction: ease-out
```

- **字体**：中文界面统一使用系统字体栈（Inter + 苹方 + 微软雅黑 + Noto Sans SC），数字与编号用等宽字体并开启 `font-feature-settings: "tnum"`。
- **间距**：一切尺寸基于 8px 网格，允许 4px 半步微调。
- **色彩**：语义色固定——错误 `error`、成功 `success`、警告复用 `tertiary`；文本与背景对比度满足 WCAG AA（正文 ≥ 4.5:1）。
- **动效**：微交互 100ms 内完成，进场 250ms 内减速到位；遵守 `prefers-reduced-motion`；只用 `transform` 与 `opacity` 做动画。

## Voice & Content Strategy（全库统一）

- **语气**：精确、平静、务实。不用感叹号，不用营销词，不说废话。
- **术语**：一个概念只用一个词（如「领用」不混用「领料/借用」），术语表随系统台账维护。
- **按钮文案**：用动宾短语说明结果（「提交领用申请」「生成对账单」），不用「确定」「提交」这类空泛词。
- **空/错状态**：空列表说明这里该有什么并给出创建入口；错误提示说明失败原因并给出下一步动作。
- **数字与日期**：表格日期用 `YYYY-MM-DD`，动态流用相对时间（「3 分钟前」）；金额保留两位小数并带千分位；数字与单位之间空一格（`16 kg`）。

## Do's and Don'ts（全库统一）

- Do 每屏只放一个实心 primary 主按钮。
- Don't 在同一视图混用直角与大圆角。
- Do 关键状态用「颜色 + 文字/图标」双重编码，不只依赖颜色。
- Don't 自造令牌之外的色值、字号与间距；确需新增时先补进 DESIGN.md。
- Do 移动端触控目标不小于 44px，现场作业不小于 48px。
