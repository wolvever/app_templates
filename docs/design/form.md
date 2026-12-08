---
version: alpha
name: 表单与测评
description: 问卷、考试、评分、报名等表单密集型系统的设计系统。示例主色为紫色，各系统按所属领域替换 colors.primary。
colors:
  primary: "#7C3AED"
  on-primary: "#FFFFFF"
  primary-light: "#E9E2F7"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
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
  input-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
    height: 40px
    padding: 0 12px
  button-submit:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 40px
    padding: 0 24px
---

# 表单与测评

## Overview

专注、引导、低压力。填表是任务不是浏览：每一屏都帮用户回答「我还要多久、现在答到哪」。考试场景追求零干扰，问卷场景追求完成率。

## Colors

- **Primary（领域主色）**：进度条、聚焦态、提交按钮。示例为紫色 #7C3AED，各系统按领域替换。
- **Primary-light**：选中项（单选/多选）底色。
- **Error #D83931**：校验错误；仅用于错误，不做必填星号以外的装饰。

## Typography

问题题干 16px/500，选项与输入 14px，说明文字 12px 辅助色。考试倒计时用等宽字体 20px 以上。量表刻度文字 12px 且不得截断。

## Layout & Spacing

问卷/考试：居中单列，内容最大宽 720px；问题分组卡片，卡内边距 20px，问题间距 24px。顶部进度条常驻。后台设计器：左侧题型栏 + 中间画布 + 右侧属性栏三栏。输入框统一 40px 高，移动端 ≥44px。

## Elevation & Depth

问题卡片白底 1px 描边；当前作答卡片 2px primary 描边聚焦。拖拽排序中的卡片用轻阴影表示「被拿起」。

## Shapes

输入框 6px 圆角，选项卡 12px，进度条全圆角。单选用圆点、多选用方块，形状语义固定不混用。

## Motion & Micro-interaction

聚焦输入框 100ms 描边变色；答完一题自动滚动到下一题（200ms，可关闭）。提交成功页对勾动效 ≤600ms。倒计时最后 5 分钟变 error 色常亮，不闪烁。

## Voice & Content Strategy

题干说人话，一题只问一件事；选项互斥且穷尽，必要时给「其他」。必填说明为什么需要（「用于发放补贴，请填写本人银行卡号」）。提交前给摘要确认页，提交后给凭证（编号/二维码/截止时间）。

## Components

- **输入框**：40px 高，标签置顶；聚焦 2px primary 描边；错误红描边 + 就地错误文字。
- **单选/多选**：选项整行可点，行高 ≥44px；选中项 primary-light 底。
- **评分/量表**：星级或 1–5 分段控件，触控目标 ≥44px，选中态 primary 填充。
- **进度条**：显示「第 3/10 题」+ 百分比；长表单支持断点续填。

## Do's and Don'ts

- Do 考试界面隐藏全局导航，只保留交卷与倒计时。
- Don't 把错误提示汇总到表单顶部；就地显示在问题下方。
- Do 提交按钮文案说明结果（「提交答卷」「确认报名」）。
- Don't 在用户作答中自动刷新或重置表单。
