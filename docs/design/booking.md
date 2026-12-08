---
version: alpha
name: 预约与日历
description: 场馆/仪器/月台预约、排班、档期、叫号系统的设计系统。示例主色为深青，各系统按所属领域替换 colors.primary。
colors:
  primary: "#0F766E"
  on-primary: "#FFFFFF"
  primary-light: "#D6ECEA"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
  success: "#2EA121"
typography:
  headline-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
rounded:
  sm: 4px
  md: 6px
  lg: 12px
  full: 9999px
spacing:
  unit: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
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
  slot-cell:
    backgroundColor: "{colors.primary-light}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    height: 48px
  slot-cell-disabled:
    backgroundColor: "{colors.background}"
    textColor: "{colors.on-surface-variant}"
  status-chip:
    rounded: "{rounded.full}"
    padding: 2px 12px
    typography: "{typography.label-sm}"
---

# 预约与日历

## Overview

清晰、确定、无歧义。预约系统的核心承诺是「你看到的就是你能约的」：占用、空闲、规则一目了然，冲突在提交前就说清。用户应感到时间被尊重。

## Colors

- **Primary（领域主色）**：可约时段、选中态、主按钮。示例为深青 #0F766E，各系统按领域替换。
- **Primary-light**：可约时段格子的底色，与 primary 文字形成柔和高亮。
- **Success #2EA121**：预约成功与已确认状态；**Error #D83931**：冲突、爽约与已关闭。
- 不可约一律用 background 灰底 + 辅助色文字，不用红色（不可约不是错误）。

## Typography

时段格内文字 12–14px；日历头部星期/日期 12px 辅助色；预约确认页的关键信息（时间、地点、凭证号）放大到 18px 以上。排队号码用等宽字体 ≥36px。

## Layout & Spacing

日历是首屏主角：桌面端左侧资源列表 + 右侧周日历；移动端默认日视图，可切周/月。时段格高 48px、间距 4px，保证触控可选。预约流程不超过 3 步：选时段 → 填信息 → 得凭证，每步有明确进度指示。

## Elevation & Depth

扁平：日历面板白卡浮于灰底；选中时段用 2px primary 描边而非阴影。弹层（时段详情、改期）用遮罩 + 居中卡片。

## Shapes

时段格 4px 小圆角（密度优先），状态徽章全圆角，卡片 12px。节假日与例外日在日历上以斜纹底或角标区分。

## Motion & Micro-interaction

选格 100ms 反馈；日历切换周/月 200ms 滑动。提交成功后凭证页入场 250ms，凭证二维码 150ms 放大聚焦一次后静止。

## Voice & Content Strategy

时间表述无歧义：用「5 月 12 日（周一）14:00–15:30」，注明时区与「提前 10 分钟到场」。不可约给原因（「已满」「设备维护」「您在黑名单期」）。取消与改期政策在确认前可见。

## Components

- **时段格**：可约 primary-light 底 + primary 字；已约灰底划线；选中 2px primary 描边；冲突提交前即时红字提示。
- **状态徽章**：待审核（辅助色）、已确认（success）、已取消（灰色划线）、爽约（error）。
- **排队/叫号屏**：当前号超大等宽字体居中，下三组号码列表预告，语音提示同步。
- **凭证页**：二维码居中 + 关键信息 + 「添加到日历」按钮。

## Do's and Don'ts

- Do 周视图标注今天与当前时刻线。
- Don't 用单纯色块区分状态而不给文字。
- Do 连续时段支持拖选，拖动时实时显示起止时间。
- Don't 让用户到提交后才发现冲突；选定时即校验。
