# 420. 线上故障复盘（Postmortem）库

| 所属领域 | 推荐开源底座 |
|---|---|
| 17 互联网、游戏与软件研发内部工具 | Wiki.js + NocoBase |

**核心定制痛点**：故障定级、时间线、Action Item 整改追踪

## 功能清单

### 核心功能

- **故障定级**：在线作答或评分，自动汇总得分、排名与分明细，评分表可配置
- **时间线**：全周期节点化追踪，状态实时可视化，关键节点自动提醒，超期自动升级
- **Action Item 整改追踪**：全周期节点化追踪，状态实时可视化，关键节点自动提醒，超期自动升级

### 通用管理功能（知识库与文档基线）

- 文档版本管理与变更对比
- 全文检索，结果高亮关键词
- 标签与多级目录管理
- 阅读权限控制与访问水印

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Wiki.js | 知识库/Wiki 系统 | https://github.com/requarks/wiki |
| NocoBase | 无代码/低代码数据建模与应用搭建底座 | https://github.com/nocobase/nocobase |


## 技术栈要求

- 主体底座：Wiki.js —— Node.js 18+；Vue 前端；数据库 PostgreSQL（推荐）/MySQL/SQLite；支持多种编辑器与 SSO
- 组合组件：NocoBase —— Node.js 18+ + TypeScript；React 18；数据库 PostgreSQL/MySQL/MariaDB；插件化扩展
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
完整基线见 [docs/design/knowledge.md](../../docs/design/knowledge.md)（知识库与文档）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "线上故障复盘（Postmortem）库 · 知识库与文档"
colors:
  primary: "#4F46E5"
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
```

### 设计要点

- 阅读优先：正文 16px、行高 1.8，行长控制在 60–80 字符
- 目录（TOC）常驻，当前阅读位置高亮
- 代码块、表格、引用样式明确区分，代码一键复制
- 全局搜索入口可见，结果页高亮关键词

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
