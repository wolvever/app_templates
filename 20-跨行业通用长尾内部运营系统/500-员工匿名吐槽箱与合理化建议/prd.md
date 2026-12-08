# 500. 员工匿名吐槽箱与合理化建议

| 所属领域 | 推荐开源底座 |
|---|---|
| 20 跨行业通用“长尾内部运营”系统 | Formbricks + Next.js |

**核心定制痛点**：匿名提交、管理层公开回复、采纳建议发积分

## 功能清单

### 核心功能

- **匿名提交**：表单字段可视化配置，移动端随时填报，支持拍照与附件
- **管理层公开回复**：作为核心功能提供，流程与字段可按本单位规则配置
- **采纳建议发积分**：积分规则可配置，自动入账，积分明细与兑换记录可查

### 通用管理功能（表单与测评基线）

- 表单字段拖拽配置，支持逻辑跳转与必填校验
- 答卷/评分自动汇总统计与导出
- 匿名/实名可配置，防重复提交
- 微信/链接/二维码多渠道分发

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Formbricks | 开源问卷/表单调研平台 | https://github.com/formbricks/formbricks |
| Next.js | 全栈 Web 框架（门户/H5/工具页） | https://github.com/vercel/next.js |


## 技术栈要求

- 主体底座：Formbricks —— Next.js + TypeScript；数据库 PostgreSQL；网站/App 内嵌问卷 SDK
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
完整基线见 [docs/design/form.md](../../docs/design/form.md)（表单与测评）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "员工匿名吐槽箱与合理化建议 · 表单与测评"
colors:
  primary: "#57534E"
  on-primary: "#FFFFFF"
  primary-light: "#EBEAEA"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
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
  input-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    rounded: "{rounded.md}"
    height: 40px
    padding: 0 12px
  input-field-focus:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
  button-submit:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    height: 40px
    padding: 0 24px
```

### 设计要点

- 问题分组呈现并显示进度，长表单支持断点续填
- 输入框高度不小于 40px，标签置顶，错误就地提示
- 评分/量表控件触控友好，选项不小于 44px
- 提交前给摘要确认页，提交后给明确凭证（编号/二维码）

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
