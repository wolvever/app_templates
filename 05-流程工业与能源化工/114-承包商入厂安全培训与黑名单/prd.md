# 114. 承包商入厂安全培训与黑名单

| 所属领域 | 推荐开源底座 |
|---|---|
| 05 流程工业与能源化工 | Moodle + NocoBase |

**核心定制痛点**：外包人员资质审核、安全考试、违章扣分

## 功能清单

### 核心功能

- **外包人员资质审核**：线上提交申请，多级审批流程可配置，支持驳回、加签与全程留痕
- **安全考试**：在线作答或评分，自动汇总得分、排名与分明细，评分表可配置
- **违章扣分**：计算规则与公式后台可配置，自动生成分项明细单据，结果可复核可导出

### 通用管理功能（表单与测评基线）

- 表单字段拖拽配置，支持逻辑跳转与必填校验
- 答卷/评分自动汇总统计与导出
- 匿名/实名可配置，防重复提交
- 微信/链接/二维码多渠道分发

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Moodle | 开源 LMS（课程/考试/证书） | https://github.com/moodle/moodle |
| NocoBase | 无代码/低代码数据建模与应用搭建底座 | https://github.com/nocobase/nocobase |


## 技术栈要求

- 主体底座：Moodle —— PHP 8；数据库 MySQL/PostgreSQL；插件生态丰富
- 组合组件：NocoBase —— Node.js 18+ + TypeScript；React 18；数据库 PostgreSQL/MySQL/MariaDB；插件化扩展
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
name: "承包商入厂安全培训与黑名单 · 表单与测评"
colors:
  primary: "#B45309"
  on-primary: "#FFFFFF"
  primary-light: "#F6EAE1"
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

- 答题界面极简无干扰：隐藏全局导航，剩余时间常驻显示，交卷需二次确认
- 问题分组呈现并显示进度，长表单支持断点续填
- 输入框高度不小于 40px，标签置顶，错误就地提示
- 评分/量表控件触控友好，选项不小于 44px
- 提交前给摘要确认页，提交后给明确凭证（编号/二维码）

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
