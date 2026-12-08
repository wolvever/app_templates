# 474. 动物救助站领养申请与回访

| 所属领域 | 推荐开源底座 |
|---|---|
| 19 公益组织、协会与社团 | Formbricks + Documenso |

**核心定制痛点**：领养人问卷筛选、领养协议电子签、定期打卡

## 功能清单

### 核心功能

- **领养人问卷筛选**：多条件组合检索，支持关键字、筛选器与权限内数据范围控制
- **领养协议电子签**：按模板自动生成单据，支持批量打印、唯一编号与电子归档
- **定期打卡**：移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证

### 通用管理功能（表单与测评基线）

- 表单字段拖拽配置，支持逻辑跳转与必填校验
- 答卷/评分自动汇总统计与导出
- 匿名/实名可配置，防重复提交
- 微信/链接/二维码多渠道分发

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
| Formbricks | 开源问卷/表单调研平台 | https://github.com/formbricks/formbricks |
| Documenso | 开源自托管电子签名 | https://github.com/documenso/documenso |


## 技术栈要求

- 主体底座：Formbricks —— Next.js + TypeScript；数据库 PostgreSQL；网站/App 内嵌问卷 SDK
- 组合组件：Documenso —— Next.js + TypeScript；数据库 PostgreSQL；node-signpdf 数字签名，支持自托管证书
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
完整基线见 [docs/design/form.md](../../docs/design/form.md)（表单与测评）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
name: "动物救助站领养申请与回访 · 表单与测评"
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
