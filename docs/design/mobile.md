---
version: alpha
name: 移动 H5 应用
description: 微信内可用的移动 H5/小程序设计系统：打卡、填报、扫码、员工与家长端。示例主色为青绿，各系统按所属领域替换 colors.primary。
colors:
  primary: "#0D9488"
  on-primary: "#FFFFFF"
  primary-light: "#D9F0EE"
  background: "#F7F8FA"
  surface: "#FFFFFF"
  on-surface: "#191F28"
  on-surface-variant: "#8590A0"
  outline: "#E5E6EB"
  error: "#D83931"
typography:
  headline-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
  button-md:
    fontFamily: "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1
rounded:
  sm: 4px
  md: 8px
  lg: 12px
  full: 9999px
spacing:
  unit: 8px
  page-padding: 16px
  card-gap: 12px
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
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    height: 44px
  list-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.card-padding}"
---

# 移动 H5 应用

## Overview

轻快、直接、单手可达。用户多在碎片时间操作（走廊里打卡、车间里扫码、家里给孩子报名），界面必须「打开即懂，三步内完成」。情绪目标是省心，不是惊喜。

## Colors

- **Primary（领域主色）**：主按钮、进度、选中态。示例为青绿 #0D9488，各系统按领域替换。
- **Background #F7F8FA**：页面底色；卡片浮于其上形成自然分组。
- **On-surface-variant #8590A0**：辅助说明、时间、状态文字。
- **Error #D83931**：表单错误与失败状态；成功反馈用 primary 而非另造绿色。

## Typography

正文 15px、行高 1.6，在室外亮屏下仍易读；页面标题 18px；辅助文字 12px 但仅用于非关键信息。金额、数量等关键数字 20px 以上并使用等宽数字。

## Layout & Spacing

单栏流式，页面左右边距 16px，卡片间距 12px。主按钮固定在底部安全区上方，吸底按钮区带顶部 1px 分隔线。列表项最小高度 56px，触控目标不小于 44px。

## Elevation & Depth

不用投影。层级靠灰底、白卡与 1px 描边；底部动作栏用顶部细线区隔。浮层（半屏弹窗）用顶部圆角 16px 与遮罩表达。

## Shapes

友好但不幼稚：卡片 12px 圆角，按钮全圆角胶囊形，输入框 8px。标签用 4px 小圆角。

## Motion & Micro-interaction

打卡、扫码成功必须有即时反馈：按钮 100ms 按压缩放 + 成功对勾动效（≤600ms）+ 震动（设备支持时）。页面切换只用简单的推入/淡出。加载用骨架屏，不用转圈菊花。

## Voice & Content Strategy

口语化但不含糊：「今天的晨检打卡」优于「日常健康信息采集」。按钮说清楚结果：「提交打卡」「预约这个时段」。失败提示给出可执行的下一步：「网络异常，已为你保存草稿，点这里重试」。

## Components

- **主按钮**：44px 高全圆角，宽度撑满页面边距内空间；一页最多一个。
- **列表卡片**：白底 12px 圆角，左侧主信息（15px），右侧状态/箭头；状态用「颜色 + 文字」双重编码。
- **表单**：标签置顶 12px 辅助色；输入框 44px 高；错误就地红字提示。
- **半屏弹窗**：用于确认与轻量选择，顶部圆角 16px，可下滑关闭。

## Do's and Don'ts

- Do 一页一事：每屏只完成一个任务。
- Don't 在移动端用悬浮按钮遮挡内容区。
- Do 弱网场景本地暂存草稿，恢复后提示继续。
- Don't 把桌面端的表格原样搬上小屏；改为卡片列表。
