# 1. 院系独立门户与师资主页

| 所属领域 | 推荐开源底座 |
|---|---|
| 01 高等教育与科研院所 | Strapi + Next.js 门户模板 |

**核心定制痛点**：各学院排版、职称展示、论文自动拉取规则不同

## 功能清单

### 核心功能

- **各学院排版**：作为核心功能提供，流程与字段可按本单位规则配置
- **职称展示**：内容经审核后发布，支持定时上下线、撤回与接收确认统计
- **论文自动拉取规则不同**：业务规则因单位或年度而异，相关字段、公式与流程必须后台可配置，禁止硬编码，并保留规则版本历史

### 通用管理功能（内容门户基线）

- 内容后台可视化编辑（CMS），非技术人员可维护
- 多栏目导航与全站搜索
- SEO 基础：自定义标题/描述、sitemap、分享卡片
- 访问统计与热门内容排行

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Strapi | 无头 CMS（内容门户/素材库的内容底座） | https://github.com/strapi/strapi |
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |
| 门户/展示站点（实现建议） | 以 Next.js/Strapi 实现公开门户：栏目管理、检索、SEO 与移动端自适应 | — |

## 技术栈要求

- 主体底座：Strapi —— Node.js 18+；React 管理端；数据库 PostgreSQL/MySQL/SQLite；REST/GraphQL 内容 API
- 组合组件：Next.js —— React 18+ + TypeScript；SSR/SSG；可部署 Vercel 或 Node/Docker 自托管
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
完整基线见 [docs/design/portal.md](../../docs/design/portal.md)（内容门户）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "院系独立门户与师资主页 · 内容门户"
colors:
  primary: "#1E40AF"
  on-primary: "#FFFFFF"
  primary-dark: "#1A3695"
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
```

### 设计要点

- 内容为王：首屏突出核心信息与服务入口，一级导航不超过 7 项
- 正文 16px、行高 1.7，长文阅读舒适；注意中文标点避头尾
- 卡片式信息组织，卡片内边距不小于 24px，图片统一比例裁切
- 移动优先的自适应布局，打印样式隐藏导航与装饰

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
