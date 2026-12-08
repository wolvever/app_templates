# 246. 事业单位固定资产盘点系统

| 所属领域 | 推荐开源底座 |
|---|---|
| 10 政务、园区与公共事业 | Snipe-IT 改造 / RuoYi |

**核心定制痛点**：扫码盘点、部门调拨、报废审批与财政报表

## 功能清单

### 核心功能

- **扫码盘点**：移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证
- **部门调拨**：库存与状态实时更新，流转全程扫码留痕，支持盘点与对账
- **报废审批与财政报表**：线上提交申请，多级审批流程可配置，支持驳回、加签与全程留痕

### 通用管理功能（企业管理后台基线）

- 角色权限（RBAC）与菜单级、按钮级权限控制
- 操作日志与登录日志，关键动作可追溯
- Excel 批量导入导出，导入前校验并生成错误报告
- 列表多条件筛选、列显示配置与排序记忆
- 系统参数与数据字典后台可配置

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Snipe-IT | 开源 IT 资产管理（条码标签/领用归还） | https://github.com/grokability/snipe-it |
| RuoYi | 企业级后台脚手架（RBAC 权限、字典、日志开箱即用） | https://github.com/yangzongzhuan/RuoYi-Vue |


## 技术栈要求

- 主体底座：Snipe-IT —— PHP 8 + Laravel；数据库 MySQL/MariaDB；内置条码/二维码标签打印
- 组合组件：RuoYi —— 后端 Java 8/11 + Spring Boot + MyBatis；前端 Vue 2 + Element UI；数据库 MySQL；缓存 Redis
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
完整基线见 [docs/design/admin.md](../../docs/design/admin.md)（企业管理后台）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "事业单位固定资产盘点系统 · 企业管理后台"
colors:
  primary: "#B91C1C"
  on-primary: "#FFFFFF"
  primary-light: "#F7E4E4"
  primary-dark: "#9D1818"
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

- 现场作业界面：戴手套可操作的大按钮（不小于 48px），弱光环境自动深色模式，拍照必传项显著标识
- 表格是核心载体：默认行高 40px，可切换 32px 紧凑模式；长文本省略并提供悬浮全文
- 页面遵循「查询区 — 表格区 — 分页区」结构；每屏仅一个实心 primary 主按钮
- 表单按分组卡片组织，必填项前置，错误提示就地显示在字段下方
- 侧边导航可折叠，面包屑定位当前位置；正文 14px 保证一屏信息密度

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
