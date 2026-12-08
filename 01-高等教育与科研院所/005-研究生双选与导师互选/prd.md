# 5. 研究生双选与导师互选

| 所属领域 | 推荐开源底座 |
|---|---|
| 01 高等教育与科研院所 | Next.js + Supabase 表单流 |

**核心定制痛点**：志愿轮次、名额动态调整、跨学科招生限制

## 功能清单

### 核心功能

- **志愿轮次**：按可配置规则自动分配或匹配，支持人工调整，过程留痕可复核
- **名额动态调整**：在线报名，名额与资格条件可配置，结果自动通知
- **跨学科招生限制**：规则参数化配置，支持权重、限制条件与回避规则的灵活组合与随时调整

### 通用管理功能（企业管理后台基线）

- 角色权限（RBAC）与菜单级、按钮级权限控制
- 操作日志与登录日志，关键动作可追溯
- Excel 批量导入导出，导入前校验并生成错误报告
- 列表多条件筛选、列显示配置与排序记忆
- 系统参数与数据字典后台可配置

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |
| Supabase | 开源 BaaS（认证/数据库/存储/实时推送） | https://github.com/supabase/supabase |
| 动态表单引擎（实现建议） | 字段可视化配置、校验规则、逻辑跳转；低代码底座自带时优先复用 | — |

## 技术栈要求

- 主体底座：Next.js —— React 18+ + TypeScript；SSR/SSG；可部署 Vercel 或 Node/Docker 自托管
- 组合组件：Supabase —— PostgreSQL + PostgREST + GoTrue 认证 + Storage + Realtime；可 Docker 自建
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
完整基线见 [docs/design/admin.md](../../docs/design/admin.md)（企业管理后台）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "研究生双选与导师互选 · 企业管理后台"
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
```

### 设计要点

- 表格是核心载体：默认行高 40px，可切换 32px 紧凑模式；长文本省略并提供悬浮全文
- 页面遵循「查询区 — 表格区 — 分页区」结构；每屏仅一个实心 primary 主按钮
- 表单按分组卡片组织，必填项前置，错误提示就地显示在字段下方
- 侧边导航可折叠，面包屑定位当前位置；正文 14px 保证一屏信息密度

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
