# 369. 4S 店钣喷车间进度看板

| 所属领域 | 推荐开源底座 |
|---|---|
| 15 汽车、出行与后市场 | Next.js + 车间大屏 |

**核心定制痛点**：拆检/钣金/底漆/面漆/抛光节点扫码、交车预警

## 功能清单

### 核心功能

- **拆检/钣金/底漆/面漆/抛光节点扫码**：移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证
- **交车预警**：阈值与规则可配置，到期或超标自动推送站内/短信/企业微信通知，支持升级机制

### 通用管理功能（数据看板与大屏基线）

- 数据源连接与定时刷新，支持多数据源汇总
- 图表拖拽配置与布局自定义
- 指标下钻与图表联动筛选
- 看板分享链接与查看权限控制

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |
| 实时大屏（实现建议） | WebSocket 实时推送 + ECharts 大屏，断线自动重连 | https://github.com/apache/echarts |

## 技术栈要求

- 主体底座：Next.js —— React 18+ + TypeScript；SSR/SSG；可部署 Vercel 或 Node/Docker 自托管
- 移动端：移动优先 H5（Vue/React）或微信小程序，复用同一后端 API
- 部署：Docker Compose；Nginx 反向代理；附件存储本地 MinIO 或云 OSS

## 技术要求

- 部署：Docker Compose 一键部署，支持私有化/内网环境，数据本地留存
- 安全：全站 HTTPS，敏感字段加密存储，登录失败锁定，关键操作审计日志
- 集成：开放 REST API 与 Webhook，便于对接 OA、财务、教务等既有系统
- 数据：支持 Excel 批量导入导出；数据库每日自动备份并定期恢复演练
- 性能：常规页面响应小于 1 秒，列表分页查询并建立必要索引
- 合规：涉及个人信息遵循《个人信息保护法》，最小化收集、可导出可删除

## 设计风格要求

本系统视觉规范遵循 [Google DESIGN.md 格式](https://github.com/google-labs-code/design.md)
（规范原文见 [docs/reference/design-md-spec.md](../../docs/reference/design-md-spec.md)），
完整基线见 [docs/design/dashboard.md](../../docs/design/dashboard.md)（数据看板与大屏）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "4S 店钣喷车间进度看板 · 数据看板与大屏"
colors:
  background: "#0A0F1E"
  surface: "#131A2E"
  surface-high: "#1B2440"
  on-surface: "#DCE3F5"
  on-surface-variant: "#8C97B8"
  primary: "#5B9EC2"
  primary-source: "#0369A1"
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
```

### 设计要点

- 深色背景降低长时间观看的视觉疲劳；关键指标数字不小于 36px 并使用等宽数字
- 一屏一主题：每块面板只回答一个业务问题，避免图表堆砌
- 异常状态用 error 色加图标双重编码，不只依赖颜色
- 图表色板顺序固定，文本与背景对比度满足 WCAG AA

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
