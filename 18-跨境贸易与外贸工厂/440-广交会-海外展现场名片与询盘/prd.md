# 440. 广交会/海外展现场名片与询盘

| 所属领域 | 推荐开源底座 |
|---|---|
| 18 跨境贸易与外贸工厂 | Next.js H5 + Dify |

**核心定制痛点**：扫码录客户、拍展品图关联、展后一键发跟进信

## 功能清单

### 核心功能

- **扫码录客户**：移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证
- **拍展品图关联**：与其他业务单据自动关联，双向跳转可查，变更联动提醒
- **展后一键发跟进信**：全周期节点化追踪，状态实时可视化，关键节点自动提醒，超期自动升级

### 通用管理功能（移动 H5 应用基线）

- 微信/手机号验证码一键登录，可选绑定企业微信
- 微信订阅消息/短信通知业务进度
- 表单草稿本地暂存，弱网环境可离线填写后补传
- 个人中心：我的提交、我的审批、我的预约

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |
| Dify | LLM 应用平台（AI 审核/抽取/问答） | https://github.com/langgenius/dify |
| 移动 H5 端（实现建议） | 移动优先 H5（Vue/React），微信内可用；复用同一后端 API | — |

## 技术栈要求

- 主体底座：Next.js —— React 18+ + TypeScript；SSR/SSG；可部署 Vercel 或 Node/Docker 自托管
- 组合组件：Dify —— Python (Flask) 后端 + React 前端；PostgreSQL + 向量库；支持主流 LLM 与私有化模型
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
完整基线见 [docs/design/mobile.md](../../docs/design/mobile.md)（移动 H5 应用）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "广交会/海外展现场名片与询盘 · 移动 H5 应用"
colors:
  primary: "#EA580C"
  on-primary: "#FFFFFF"
  primary-light: "#FCEBE2"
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

- 单手操作：主按钮固定在底部安全区上方，触控目标不小于 44px
- 一页一事：每屏只完成一个任务，减少跳转与滚动
- 扫码/打卡等高频操作给出震动或动效即时反馈
- 弱网场景：骨架屏加载、表单本地暂存、失败可重试

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
