# 103. 安全生产隐患随手拍与整改

| 所属领域 | 推荐开源底座 |
|---|---|
| 04 离散制造与工业生产 | Infisical |

**核心定制痛点**：员工匿名上报、EHS 派单整改、积分奖励

## 功能清单

### 核心功能

- **员工匿名上报**：表单字段可视化配置，移动端随时填报，支持拍照与附件
- **EHS 派单整改**：问题—整改—验证闭环管理，超期未改自动升级提醒
- **积分奖励**：积分规则可配置，自动入账，积分明细与兑换记录可查

### 通用管理功能（移动 H5 应用基线）

- 微信/手机号验证码一键登录，可选绑定企业微信
- 微信订阅消息/短信通知业务进度
- 表单草稿本地暂存，弱网环境可离线填写后补传
- 个人中心：我的提交、我的审批、我的预约

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Infisical | 开源密钥/配置管理（Node） | https://github.com/Infisical/infisical |


## 技术栈要求

- 主体底座：Infisical —— Node.js + Next.js + MongoDB/PostgreSQL；密钥托管/轮换/审计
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
name: "安全生产隐患随手拍与整改 · 移动 H5 应用"
colors:
  primary: "#334155"
  on-primary: "#FFFFFF"
  primary-light: "#E7E8EB"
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
