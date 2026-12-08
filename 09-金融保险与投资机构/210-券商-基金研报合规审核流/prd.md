# 210. 券商/基金研报合规审核流

| 所属领域 | 推荐开源底座 |
|---|---|
| 09 金融、保险与投资机构 | Flowable + Wiki |

**核心定制痛点**：分析师提交研报、质控/合规批注留痕、发布归档

## 功能清单

### 核心功能

- **分析师提交研报**：多维度对比分析，图表呈现差异，结果支持导出
- **质控/合规批注留痕**：在线批注与评论，批注定位到具体内容，支持回复与解决状态跟踪
- **发布归档**：结构化台账管理，支持附件上传、关键字检索、批量导入导出与定期归档

### 通用管理功能（知识库与文档基线）

- 文档版本管理与变更对比
- 全文检索，结果高亮关键词
- 标签与多级目录管理
- 阅读权限控制与访问水印

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Flowable | BPMN 2.0 工作流引擎（多级审批） | https://github.com/flowable/flowable-engine |
| Wiki.js | 知识库/Wiki 系统 | https://github.com/requarks/wiki |


## 技术栈要求

- 主体底座：Flowable —— Java 11+；可嵌入 Spring Boot 或独立部署；数据库 MySQL/PostgreSQL
- 组合组件：Wiki.js —— Node.js 18+；Vue 前端；数据库 PostgreSQL（推荐）/MySQL/SQLite；支持多种编辑器与 SSO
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
name: "券商/基金研报合规审核流 · 知识库与文档"
colors:
  primary: "#065F46"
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
