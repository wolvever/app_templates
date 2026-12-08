# 475. 公益支教老师招募与行程管理

| 所属领域 | 推荐开源底座 |
|---|---|
| 19 公益组织、协会与社团 | Cal.com + NocoBase |

**核心定制痛点**：简历筛选、面试排期、支教点物资与安全打卡

## 功能清单

### 核心功能

- **简历筛选**：多条件组合检索，支持关键字、筛选器与权限内数据范围控制
- **面试排期**：日历视图展示占用情况，提交时自动检测冲突，支持改期与取消策略
- **支教点物资与安全打卡**：移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证

### 通用管理功能（预约与日历基线）

- 资源/人员日历维护，支持节假日与例外日
- 预约规则配置：时段、容量、提前量、黑名单
- 预约审核、改期与取消策略可配置
- 到场核销/签到，爽约自动记录

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Cal.com | 开源预约调度（原 cal.com 仓库，现名 cal.diy） | https://github.com/calcom/cal.diy |
| NocoBase | 无代码/低代码数据建模与应用搭建底座 | https://github.com/nocobase/nocobase |


## 技术栈要求

- 主体底座：Cal.com —— Next.js + tRPC + Prisma；数据库 PostgreSQL；支持 CalDAV/视频会议集成
- 组合组件：NocoBase —— Node.js 18+ + TypeScript；React 18；数据库 PostgreSQL/MySQL/MariaDB；插件化扩展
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
完整基线见 [docs/design/booking.md](../../docs/design/booking.md)（预约与日历）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "公益支教老师招募与行程管理 · 预约与日历"
colors:
  primary: "#E11D48"
  on-primary: "#FFFFFF"
  primary-light: "#FBE4E9"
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
