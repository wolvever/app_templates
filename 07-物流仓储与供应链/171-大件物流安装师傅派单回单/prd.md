# 171. 大件物流安装师傅派单回单

| 所属领域 | 推荐开源底座 |
|---|---|
| 07 物流仓储与供应链 | Next.js H5 + 电子签 |

**核心定制痛点**：预约上门、安装完工拍照、客户电子签收

## 功能清单

### 核心功能

- **预约上门**：日历视图展示占用情况，提交时自动检测冲突，支持改期与取消策略
- **安装完工拍照**：移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证
- **客户电子签收**：按模板自动生成单据，支持批量打印、唯一编号与电子归档

### 通用管理功能（预约与日历基线）

- 资源/人员日历维护，支持节假日与例外日
- 预约规则配置：时段、容量、提前量、黑名单
- 预约审核、改期与取消策略可配置
- 到场核销/签到，爽约自动记录

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |
| 移动 H5 端（实现建议） | 移动优先 H5（Vue/React），微信内可用；复用同一后端 API | — |
| 电子签名（实现建议） | Documenso 自托管电子签，或 signature_pad 手写签名 + 存证 | https://github.com/documenso/documenso |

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
- 签署：电子签名须带时间戳与签署存证，文件签署后不可篡改

## 设计风格要求

本系统视觉规范遵循 [Google DESIGN.md 格式](https://github.com/google-labs-code/design.md)
（规范原文见 [docs/reference/design-md-spec.md](../../docs/reference/design-md-spec.md)），
完整基线见 [docs/design/booking.md](../../docs/design/booking.md)（预约与日历）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "大件物流安装师傅派单回单 · 预约与日历"
colors:
  primary: "#0F766E"
  on-primary: "#FFFFFF"
  primary-light: "#E2EFEE"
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
