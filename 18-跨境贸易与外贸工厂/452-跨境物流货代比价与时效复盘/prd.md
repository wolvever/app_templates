# 452. 跨境物流货代比价与时效复盘

| 所属领域 | 推荐开源底座 |
|---|---|
| 18 跨境贸易与外贸工厂 | NocoBase + Metabase |

**核心定制痛点**：美森/以星/空派不同渠道报价对比、实际妥投复盘

## 功能清单

### 核心功能

- **美森/以星/空派不同渠道报价对比**：计算规则与公式后台可配置，自动生成分项明细单据，结果可复核可导出
- **实际妥投复盘**：作为核心功能提供，流程与字段可按本单位规则配置

### 通用管理功能（数据看板与大屏基线）

- 数据源连接与定时刷新，支持多数据源汇总
- 图表拖拽配置与布局自定义
- 指标下钻与图表联动筛选
- 看板分享链接与查看权限控制

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| NocoBase | 无代码/低代码数据建模与应用搭建底座 | https://github.com/nocobase/nocobase |
| Metabase | 开源 BI 看板（业务库直连建模） | https://github.com/metabase/metabase |


## 技术栈要求

- 主体底座：NocoBase —— Node.js 18+ + TypeScript；React 18；数据库 PostgreSQL/MySQL/MariaDB；插件化扩展
- 组合组件：Metabase —— Clojure 后端 + React 前端；元数据库 PostgreSQL/MySQL；直连各类 SQL 数据源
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
name: "跨境物流货代比价与时效复盘 · 数据看板与大屏"
colors:
  background: "#0A0F1E"
  surface: "#131A2E"
  surface-high: "#1B2440"
  on-surface: "#DCE3F5"
  on-surface-variant: "#8C97B8"
  primary: "#F19261"
  primary-source: "#EA580C"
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
