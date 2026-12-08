---
version: alpha
name: 内容门户
description: 院系门户、公示墙、内部集市、溯源页等对外展示站点的设计系统。示例主色为品红，各系统按所属领域替换 colors.primary。
colors:
  primary: "#DB2777"
  on-primary: "#FFFFFF"
  primary-dark: "#B41E63"
  background: "#FFFFFF"
  surface: "#F7F7F8"
  on-surface: "#1A1C1E"
  on-surface-variant: "#5F6368"
  outline: "#E0E0E0"
typography:
  headline-lg:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.25
  headline-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.35
  body-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.7
  label-sm:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4
rounded:
  sm: 4px
  md: 8px
  lg: 16px
  full: 9999px
spacing:
  unit: 8px
  section-gap: 64px
  container-max: 1200px
  card-padding: 24px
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
  nav-link:
    textColor: "{colors.on-surface}"
    typography: "{typography.label-sm}"
    padding: 8px 16px
  nav-link-active:
    textColor: "{colors.primary}"
  card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.card-padding}"
---

# 内容门户

## Overview

开放、可信、有呼吸感。门户是机构的门面：访客在 10 秒内要能找到入口，内容要能安心读完。版面像一份编排得当的刊物——留白是内容的一部分，不是浪费。

## Colors

- **Primary（领域主色）**：导航当前项、关键链接与主按钮。示例为品红 #DB2777，各系统按领域替换；门户主色用量要省，让内容成为主角。
- **Background #FFFFFF**：阅读底色；**Surface #F7F7F8** 仅用于卡片与区块分隔。
- **On-surface-variant #5F6368**：摘要、日期、来源等元信息。

## Typography

标题 28/20px 两级为主，正文 16px、行高 1.7，行长 60–80 字符。中文标点避头尾；段落间距大于行距，形成清晰节奏。列表与表格优先于大段文字。

## Layout & Spacing

移动优先的单栏流，桌面端容器最大宽 1200px 居中。区块间距 64px，卡片内边距 24px。首屏放核心信息与服务入口；一级导航不超过 7 项，超出收进「更多」。

## Elevation & Depth

几乎扁平：靠留白与细分隔线组织。仅浮层（搜索弹层、移动菜单）使用轻阴影。卡片默认无阴影，hover 时浮现 1px primary 描边表示可点。

## Shapes

现代柔和：卡片 16px 圆角，图片 8px，按钮 8px 或胶囊。图片比例统一（16:9 或 4:3），裁切不拉伸。

## Motion & Micro-interaction

滚动入场允许轻微的 250ms 上浮淡入，一次只动一组。导航与链接 100ms 变色。不搞视差滚动与自动轮播；轮播若必需，提供暂停与指示点。

## Voice & Content Strategy

面向访客写作：先说结论，少用内部黑话与缩写；必须用的缩写首次出现给全称。标题即摘要（「2026 年研究生双选工作安排」优于「通知」）。日期、联系人、附件齐全。

## Components

- **导航**：吸顶，当前项 primary 色 + 底部 2px 指示条；移动端收为抽屉。
- **卡片**：灰底 16px 圆角，标题 20px + 摘要 2 行截断 + 元信息 13px。
- **搜索**：全站搜索入口常驻导航右侧，结果页高亮关键词。
- **页脚**：联系方式、地址、备案号、友情链接；深色区块可用 on-surface 底白字。

## Do's and Don'ts

- Do 打印样式隐藏导航与装饰，只留正文。
- Don't 使用自动播放的弹窗广告式公告；重要通知用顶部通栏。
- Do 图片提供有意义的替代文本。
- Don't 让正文行宽超过 80 字符。
