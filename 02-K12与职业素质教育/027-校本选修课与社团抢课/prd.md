# 27. 校本选修课与社团抢课

| 所属领域 | 推荐开源底座 |
|---|---|
| 02 K12 与职业/素质教育 | Next.js + Supabase |

**核心定制痛点**：年级限制、走班教室冲突、家长端 H5 抢课

## 功能清单

### 核心功能

- **年级限制**：规则参数化配置，支持权重、限制条件与回避规则的灵活组合与随时调整
- **走班教室冲突**：提交时自动检测冲突，并给出可用的替代时段或资源建议
- **家长端 H5 抢课**：作为核心功能提供，流程与字段可按本单位规则配置

### 通用管理功能（移动 H5 应用基线）

- 微信/手机号验证码一键登录，可选绑定企业微信
- 微信订阅消息/短信通知业务进度
- 表单草稿本地暂存，弱网环境可离线填写后补传
- 个人中心：我的提交、我的审批、我的预约

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |
| Supabase | 开源 BaaS（认证/数据库/存储/实时推送） | https://github.com/supabase/supabase |


## 技术栈要求

- 主体底座：Next.js —— React 18+ + TypeScript；SSR/SSG；可部署 Vercel 或 Node/Docker 自托管
- 组合组件：Supabase —— PostgreSQL + PostgREST + GoTrue 认证 + Storage + Realtime；可 Docker 自建
- 移动端：移动优先 H5（Vue/React）或微信小程序，复用同一后端 API
- 部署：Docker Compose；Nginx 反向代理；附件存储本地 MinIO 或云 OSS

## 技术要求

- 部署：Docker Compose 一键部署，支持私有化/内网环境，数据本地留存
- 安全：全站 HTTPS，敏感字段加密存储，登录失败锁定，关键操作审计日志
- 集成：开放 REST API 与 Webhook，便于对接 OA、财务、教务等既有系统
- 数据：支持 Excel 批量导入导出；数据库每日自动备份并定期恢复演练
- 性能：常规页面响应小于 1 秒，列表分页查询并建立必要索引
- 合规：涉及个人信息遵循《个人信息保护法》，最小化收集、可导出可删除
- 并发：热点操作（抢课/抽签/报名）经队列削峰，防重复提交，结果幂等

## 设计风格要求

本系统视觉规范遵循 [Google DESIGN.md 格式](https://github.com/google-labs-code/design.md)
（规范原文见 [docs/reference/design-md-spec.md](../../docs/reference/design-md-spec.md)），
完整基线见 [docs/design/mobile.md](../../docs/design/mobile.md)（移动 H5 应用）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "校本选修课与社团抢课 · 移动 H5 应用"
colors:
  primary: "#0D9488"
  on-primary: "#FFFFFF"
  primary-light: "#E2F2F1"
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
    typography: "{typography.button-md}"
    rounded: "{rounded.full}"
    height: 44px
  list-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.lg}"
    padding: "{spacing.card-padding}"
```

### 设计要点

- 高并发操作页：倒计时居中醒目，按钮防抖并有排队等待态，结果页明确成功或失败原因
- 单手操作：主按钮固定在底部安全区上方，触控目标不小于 44px
- 一页一事：每屏只完成一个任务，减少跳转与滚动
- 扫码/打卡等高频操作给出震动或动效即时反馈
- 弱网场景：骨架屏加载、表单本地暂存、失败可重试

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
