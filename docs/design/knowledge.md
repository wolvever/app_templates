---
version: alpha
name: 知识库与文档
description: SOP 手册、知识库、政策库、文档中心的设计系统。示例主色为石灰灰，各系统按所属领域替换 colors.primary。
colors:
  primary: "#57534E"
  on-primary: "#FFFFFF"
  background: "#FFFFFF"
  surface: "#F7F7F8"
  on-surface: "#1A1C1E"
  on-surface-variant: "#5F6368"
  outline: "#E0E0E0"
typography:
  headline-lg:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.3
  headline-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.8
  code-sm:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, monospace"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.6
rounded:
  sm: 4px
  md: 8px
  lg: 12px
  full: 9999px
spacing:
  unit: 8px
  paragraph-gap: 16px
  content-max: 760px
  card-padding: 16px
motion:
  state-change:
    duration: 100ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 250ms
    delay: 0ms
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"
components:
  toc-link:
    textColor: "{colors.on-surface-variant}"
    typography: "{typography.body-md}"
    padding: 4px 12px
  toc-link-active:
    textColor: "{colors.primary}"
  callout:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
    padding: 16px
---

# 知识库与文档

## Overview

安静、耐读、可信赖。文档的价值在被读懂与被找到：排版让位于内容，检索与导航永远在手边。读者应能一口气读完一篇 SOP 而不眼累。

## Colors

- **Background #FFFFFF**：阅读底色；**Surface #F7F7F8** 用于提示块、表格表头与代码块。
- **Primary（领域主色）**：链接、当前目录项、引用条左边线。示例为石灰灰 #57534E，各系统按领域替换；知识库主色宜沉稳。
- 提示块按语义着色：注意（primary 系）、警告（tertiary/琥珀系）、危险（error 系），左 4px 边线 + 浅底。

## Typography

正文 16px、行高 1.8，行长 60–80 字符；标题两级（24/18px）足以组织大多数文档；代码 13px 等宽字体。标题层级不得跳级（H2 之后才能 H3）。

## Layout & Spacing

三栏：左侧文档树（可折叠）+ 中间正文（最大 760px）+ 右侧页内目录（宽屏常驻，窄屏收起）。段落间距 16px；正文与目录间距 32px。移动端单栏，页内目录收进顶部折叠条。

## Elevation & Depth

完全扁平：靠留白、细分隔线与字重分层。唯一起浮的是搜索弹层与快捷键面板（居中卡片 + 遮罩）。

## Shapes

代码块与提示块 8px 圆角，表格 8px 圆角带 1px 描边，按钮 8px。引用条左 4px 粗边 + 浅灰底。

## Motion & Micro-interaction

几乎不动：目录滚动高亮 100ms 切换；文档切换 150ms 淡入。代码复制按钮点击后 150ms 变为对勾。不搞滚动驱动的段落动画。

## Voice & Content Strategy

文档即产品：标题说清主题与对象（「危化品领用 SOP（实验员版）」）；步骤用编号列表，一步一个动作；每篇标注更新时间、负责人与适用范围。过时文档顶部标黄条提示并链接新版。

## Components

- **文档树**：三级以内，当前文档 primary 色高亮；未读更新有小圆点。
- **页内目录（TOC）**：当前小节高亮，点击平滑滚动定位。
- **提示块（callout）**：浅底 + 左边线 + 图标，用于注意/警告/危险三级。
- **搜索**：全局 `Ctrl/⌘+K`，结果按标题与正文匹配分组，关键词高亮。

## Do's and Don'ts

- Do 每篇文档开头给一段「这篇讲什么、给谁看」。
- Don't 用图片截图承载关键文字信息；文字必须可检索。
- Do 代码与命令提供一键复制。
- Don't 让目录超过三级；更深的层级拆成多篇。
