---
version: alpha
name: 企业管理后台
description: 台账、审批、资产、内部管理系统的默认设计系统。示例主色为教育蓝，各系统按所属领域替换 colors.primary。
colors:
  primary: "#1E40AF"
  on-primary: "#FFFFFF"
  primary-light: "#E4E8F5"
  primary-dark: "#1A3695"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
  success: "#2EA121"
typography:
  headline-lg:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  headline-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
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
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 32px
    padding: 0 16px
  button-primary-hover:
    backgroundColor: "{colors.primary-dark}"
  data-table-row:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    height: 40px
  data-table-row-hover:
    backgroundColor: "{colors.primary-light}"
---

# 企业管理后台

## Overview

专业、克制、高密度。用户是每天重复操作的员工，效率高于惊艳。界面应让人感到可靠与有序：信息层级靠排版与留白区分，不靠色彩堆砌。情绪目标是「无需学习即可上手」。

## Colors

- **Primary（领域主色）**：只用于主按钮、当前导航项、关键链接与选中态。示例为教育蓝 #1E40AF，各系统按领域替换。
- **Background #F5F6F8**：页面底色，比纯白更能衬托白色卡片。
- **Surface #FFFFFF**：表格、表单、卡片的承载面。
- **On-surface #1F2329 / #646A73**：主文本与辅助文本（时间、编号、说明）。
- **Error #D83931 / Success #2EA121**：只表达状态，不做装饰。

## Typography

正文 14px 保证一屏信息密度；页面标题 20px、卡片标题 16px；辅助信息 12px 但对比度不得低于 AA。数字列右对齐并开启等宽数字（`tnum`），金额、数量一眼可对位。

## Layout & Spacing

经典三段式：左侧导航（可折叠为 64px 图标栏）+ 顶部栏 + 内容区。内容区自上而下为「查询区 — 表格区 — 分页区」。间距基于 8px 网格：卡片内边距 16px，卡片间距 16px，表单字段纵向间距 16px。内容区最大宽度不设限，表格列宽自适应。

## Elevation & Depth

扁平为主：层级靠底色反差（灰底白卡）与 1px `outline` 描边表达。仅下拉菜单、弹窗、悬浮提示使用轻阴影（`0 4px 16px rgba(0,0,0,0.08)`）。

## Shapes

小圆角的工程感：输入框与按钮 6px，卡片 12px，标签与徽章 4px 或全圆角。同一页面圆角档位不超过两种。

## Motion & Micro-interaction

只在状态反馈处动：按钮 hover 100ms 变色，表格行 hover 出底色，弹窗 250ms 淡入上移。表格数据刷新不动画。遵守 `prefers-reduced-motion`。

## Voice & Content Strategy

列名用名词（「领用人」「归还日期」），操作用动宾（「新增领用」「导出明细」）。删除与作废必须二次确认并说明后果。空表格显示「暂无数据」并给出新建入口。

## Components

- **按钮**：主按钮实心 primary、32px 高；次按钮描边；危险操作用 error 描边按钮，不用实心红。
- **表格**：表头 12px 辅助色加粗，行高 40px，可切 32px 紧凑模式；行 hover 显 primary-light；操作列放最右，超过两个操作收进「更多」。
- **表单**：标签置顶，必填星号前置；错误提示红字显示在字段下方并保留占位，不挤压布局。
- **弹窗**：宽度 520px/720px 两档；底部按钮右对齐，主按钮在右。

## Do's and Don'ts

- Do 查询条件超过 4 个时折叠为「高级筛选」。
- Don't 用 primary 色装饰标题或表头。
- Do 批量操作在勾选后于表格顶部浮现操作栏。
- Don't 把破坏性操作放在行内显眼位置。
