# 331. 活动公关礼仪/模特通告预约

| 所属领域 | 推荐开源底座 |
|---|---|
| 13 传媒、广告与 MCN 机构 | Strapi + Next.js |

**核心定制痛点**：模卡展示、身高形象筛选、通告确认与结算

## 功能清单

### 核心功能

- **模卡展示**：内容经审核后发布，支持定时上下线、撤回与接收确认统计
- **身高形象筛选**：多条件组合检索，支持关键字、筛选器与权限内数据范围控制
- **通告确认与结算**：计算规则与公式后台可配置，自动生成分项明细单据，结果可复核可导出

### 通用管理功能（预约与日历基线）

- 资源/人员日历维护，支持节假日与例外日
- 预约规则配置：时段、容量、提前量、黑名单
- 预约审核、改期与取消策略可配置
- 到场核销/签到，爽约自动记录

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Strapi | 无头 CMS（内容门户/素材库的内容底座） | https://github.com/strapi/strapi |
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |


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
完整基线见 [docs/design/booking.md](../../docs/design/booking.md)（预约与日历）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "活动公关礼仪/模特通告预约 · 预约与日历"
colors:
  primary: "#7C3AED"
  on-primary: "#FFFFFF"
  primary-light: "#EFE7FD"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
  success: "#2EA121"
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
  slot-cell:
    backgroundColor: "{colors.primary-light}"
    textColor: "{colors.primary}"
    rounded: "{rounded.sm}"
    height: 48px
  slot-cell-disabled:
    backgroundColor: "{colors.background}"
    textColor: "{colors.on-surface-variant}"
  status-chip:
    rounded: "{rounded.full}"
    padding: 2px 12px
    typography: "{typography.label-sm}"
```

### 设计要点

- 日历是首屏主角：空闲/占用/冲突三态用色块加文字双重编码
- 不可约时段置灰并说明原因（已满/维护/黑名单）
- 预约流程不超过 3 步：选时段、填信息、得凭证
- 时区、重复规则与改期政策在确认页清晰展示

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
