---
version: alpha
name: 数据看板与大屏
description: BI 看板、车间大屏、实时监控墙的深色设计系统。primary 为大屏亮版，primary-source 为领域原始主色。
colors:
  background: "#0A0F1E"
  surface: "#131A2E"
  surface-high: "#1B2440"
  on-surface: "#DCE3F5"
  on-surface-variant: "#8C97B8"
  primary: "#6D83CB"
  primary-source: "#1E40AF"
  outline: "#2A3350"
  error: "#F2B8B5"
  success: "#7BD88F"
typography:
  kpi-number:
    fontFamily: "JetBrains Mono, SFMono-Regular, Consolas, monospace"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.1
  headline-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.3
  body-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
rounded:
  sm: 4px
  md: 8px
  lg: 12px
  full: 9999px
spacing:
  unit: 8px
  card-gap: 16px
  card-padding: 20px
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
  kpi-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
    padding: "{spacing.card-padding}"
  alert-banner:
    backgroundColor: "{colors.surface-high}"
    textColor: "{colors.error}"
    rounded: "{rounded.md}"
    padding: 12px
---

# 数据看板与大屏

## Overview

冷静、聚焦、远距离可读。看板的价值在于「扫一眼就知道正不正常」：正常时几乎隐形，异常时立刻抓住视线。大屏按 3 米观看距离设计，管理端看板可复用同一令牌在浏览器近距离查看。

## Colors

- **Background #0A0F1E**：深蓝黑底，降低光污染与长时间观看的疲劳。
- **Surface / Surface-high**：面板两层递进，靠明度而非描边分层。
- **Primary（大屏亮版）**：领域主色调亮后用于主强调与主数据系列；原始领域色存于 `primary-source` 备查。
- **Error #F2B8B5 / Success #7BD88F**：深色底上的柔化语义色；异常状态必须同时给图标或文字，不只靠颜色。

## Typography

KPI 数字 ≥36px、等宽字体、700 字重，是大屏的第一公民；面板标题 20px；坐标轴与图例 13px 辅助色。大屏标题 ≥28px。任何文字与背景对比度 ≥ 4.5:1。

## Layout & Spacing

12 列网格，面板间距 16px，面板内边距 20px。一屏一主题：首屏放总览 KPI 带（4–6 个）+ 2–3 块主面板；每块面板只回答一个业务问题。管理端看板允许滚动，大屏整屏不滚动。

## Elevation & Depth

深色体系不用投影：层级靠 surface 三级明度。告警条（alert-banner）常驻顶部或吸底，等级高于一切面板。

## Shapes

面板 8px 圆角，KPI 卡 8px，徽章全圆角。图表网格线用 `outline` 色 1px 虚线，轴线省略。

## Motion & Micro-interaction

数据刷新允许 300ms 数值滚动过渡；图表入场只画一次，不循环。告警可闪烁但 ≤3 次后常亮，且整体遵守 `prefers-reduced-motion`。自动轮播屏间隔 ≥15s 并提供手动切换。

## Voice & Content Strategy

指标名用业务语言（「今日产量」「超时未处理」），不用技术名词。同比/环比必须标明口径。告警文案 = 现象 + 位置 + 建议动作（「3 号产线停机 12 分钟，请派维修」）。

## Components

- **KPI 卡**：大数字 + 指标名 + 环比箭头；异常时整张卡边线变 error 色。
- **图表面板**：标题 20px + 可选时间切换（日/周/月）+ 图表区；空数据显示「暂无数据」而非空白。
- **告警条**：error 色文字 + 图标 + 时间；多条轮播，可点击跳明细。
- **图表色板**：主系列 primary，其后按固定顺序取色；同一屏幕同一维度颜色含义一致。

## Do's and Don'ts

- Do 图表默认从 0 开始的纵轴；截断轴必须显著标注。
- Don't 使用 3D 图表、饼图超过 5 个扇区、双纵轴。
- Do 实时数据标明最后更新时间。
- Don't 在大屏上放可交互的小按钮；交互留给管理端。
