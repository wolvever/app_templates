#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 514 prd.md files + domain README.md files + data/systems.json
from data/source.md. See README.md for usage."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "source.md"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from oss_catalog import EXTRA_OSS, KWS_EXISTING, FALLBACK_POOLS  # noqa: E402

# ---------------------------------------------------------------- OSS catalog
# name -> dict(url, role, stack, arch, aliases)
OSS = {
    "RuoYi": dict(url="https://github.com/yangzongzhuan/RuoYi-Vue",
        role="企业级后台脚手架（RBAC 权限、字典、日志开箱即用）",
        stack="后端 Java 8/11 + Spring Boot + MyBatis；前端 Vue 2 + Element UI；数据库 MySQL；缓存 Redis",
        arch="admin", aliases=["ruoyi", "若依"]),
    "JeecgBoot": dict(url="https://github.com/jeecgboot/JeecgBoot",
        role="低代码企业后台（在线表单/报表、代码生成器）",
        stack="后端 Java 8/17 + Spring Boot + MyBatis-Plus；前端 Vue 3 + Ant Design Vue；数据库 MySQL；缓存 Redis",
        arch="admin", aliases=["jeecgboot", "jeecg"]),
    "Yudao": dict(url="https://github.com/YunaiV/ruoyi-vue-pro",
        role="企业级后台（单体）；微服务版见 yudao-cloud",
        stack="后端 Java 8/17 + Spring Boot（单体）或 Spring Cloud（yudao-cloud）；前端 Vue 3 + Element Plus；数据库 MySQL；缓存 Redis",
        arch="admin", aliases=["芋道", "yudao"]),
    "Vben Admin": dict(url="https://github.com/vbenjs/vue-vben-admin",
        role="前端管理台框架（需搭配后端 API）",
        stack="Vue 3 + TypeScript + Vite + Ant Design Vue；对接任意后端 REST API",
        arch="admin", aliases=["vben"]),
    "NocoBase": dict(url="https://github.com/nocobase/nocobase",
        role="无代码/低代码数据建模与应用搭建底座",
        stack="Node.js 18+ + TypeScript；React 18；数据库 PostgreSQL/MySQL/MariaDB；插件化扩展",
        arch="admin", aliases=["nocobase"]),
    "Directus": dict(url="https://github.com/directus/directus",
        role="数据库直连的无头 CMS/数据管理平台",
        stack="Node.js 18+；Vue 3 管理端；数据库 PostgreSQL/MySQL/SQLite/SQL Server；自动生成 REST/GraphQL API",
        arch="admin", aliases=["directus"]),
    "Baserow": dict(url="https://github.com/baserow/baserow",
        role="开源多维表格（Airtable 替代）",
        stack="Python 3 + Django；前端 Nuxt/Vue；数据库 PostgreSQL",
        arch="admin", aliases=["baserow"]),
    "Teable": dict(url="https://github.com/teableio/teable",
        role="开源多维表格（实时协同）",
        stack="TypeScript 全栈（Next.js + NestJS）；数据库 PostgreSQL；实时协同",
        arch="admin", aliases=["teable", "维格表"]),
    "Next.js": dict(url="https://github.com/vercel/next.js",
        role="全栈 Web 框架（门户/H5/工具页）",
        stack="React 18+ + TypeScript；SSR/SSG；可部署 Vercel 或 Node/Docker 自托管",
        arch=None, aliases=["next.js", "nextjs", "next"]),
    "Supabase": dict(url="https://github.com/supabase/supabase",
        role="开源 BaaS（认证/数据库/存储/实时推送）",
        stack="PostgreSQL + PostgREST + GoTrue 认证 + Storage + Realtime；可 Docker 自建",
        arch=None, aliases=["supabase"]),
    "shadcn/ui": dict(url="https://github.com/shadcn-ui/ui",
        role="组件库（源码复制式，配合 Tailwind）",
        stack="React + Tailwind CSS + Radix UI；组件源码入仓，可自由修改",
        arch=None, aliases=["shadcn"]),
    "Refine": dict(url="https://github.com/refinedev/refine",
        role="React 管理台元框架",
        stack="React + TypeScript；对接任意 REST/GraphQL 后端；Ant Design/MUI 可选",
        arch="admin", aliases=["refine"]),
    "Blitz.js": dict(url="https://github.com/blitz-js/blitz",
        role="全栈 React 框架（约定式 CRUD）",
        stack="Next.js 全栈 + Prisma ORM；数据库 PostgreSQL/MySQL",
        arch=None, aliases=["blitz"]),
    "Appsmith": dict(url="https://github.com/appsmithorg/appsmith",
        role="内部工具低代码平台（拖拽生成管理面板）",
        stack="Java 后端 + React 前端；MongoDB 存应用定义；直连 MySQL/PostgreSQL/REST",
        arch="admin", aliases=["appsmith"]),
    "ToolJet": dict(url="https://github.com/ToolJet/ToolJet",
        role="内部工具低代码平台",
        stack="NestJS + React；数据库 PostgreSQL；拖拽生成，支持 JS 扩展",
        arch="admin", aliases=["tooljet"]),
    "Budibase": dict(url="https://github.com/Budibase/budibase",
        role="内部工具低代码平台",
        stack="Node.js + Svelte；内置 CouchDB，支持外部 SQL 数据源",
        arch="admin", aliases=["budibase"]),
    "Strapi": dict(url="https://github.com/strapi/strapi",
        role="无头 CMS（内容门户/素材库的内容底座）",
        stack="Node.js 18+；React 管理端；数据库 PostgreSQL/MySQL/SQLite；REST/GraphQL 内容 API",
        arch="portal", aliases=["strapi"]),
    "Payload CMS": dict(url="https://github.com/payloadcms/payload",
        role="TypeScript 原生无头 CMS（代码即配置）",
        stack="TypeScript/Next.js；数据库 PostgreSQL/MongoDB；字段级权限",
        arch="portal", aliases=["payload"]),
    "Wiki.js": dict(url="https://github.com/requarks/wiki",
        role="知识库/Wiki 系统",
        stack="Node.js 18+；Vue 前端；数据库 PostgreSQL（推荐）/MySQL/SQLite；支持多种编辑器与 SSO",
        arch="knowledge", aliases=["wiki.js", "wikijs", "wiki"]),
    "Outline": dict(url="https://github.com/outline/outline",
        role="团队知识库（Notion 开源替代）",
        stack="Node.js 18+；React；数据库 PostgreSQL；缓存 Redis；支持 OIDC 登录",
        arch="knowledge", aliases=["outline"]),
    "AppFlowy": dict(url="https://github.com/AppFlowy-IO/AppFlowy",
        role="Notion 开源替代（本地优先）",
        stack="Rust 后端 + Flutter 客户端；本地优先存储",
        arch="knowledge", aliases=["appflowy", "notion 替代", "notion"]),
    "Discourse": dict(url="https://github.com/discourse/discourse",
        role="社区/论坛系统",
        stack="Ruby on Rails + Ember.js；数据库 PostgreSQL；缓存 Redis",
        arch="portal", aliases=["discourse"]),
    "Formbricks": dict(url="https://github.com/formbricks/formbricks",
        role="开源问卷/表单调研平台",
        stack="Next.js + TypeScript；数据库 PostgreSQL；网站/App 内嵌问卷 SDK",
        arch="form", aliases=["formbricks"]),
    "Flowable": dict(url="https://github.com/flowable/flowable-engine",
        role="BPMN 2.0 工作流引擎（多级审批）",
        stack="Java 11+；可嵌入 Spring Boot 或独立部署；数据库 MySQL/PostgreSQL",
        arch=None, aliases=["flowable"]),
    "n8n": dict(url="https://github.com/n8n-io/n8n",
        role="工作流自动化编排（通知/数据同步）",
        stack="Node.js 20+；可视化编排；数据库 SQLite/PostgreSQL；400+ 集成节点",
        arch=None, aliases=["n8n"]),
    "Dify": dict(url="https://github.com/langgenius/dify",
        role="LLM 应用平台（AI 审核/抽取/问答）",
        stack="Python (Flask) 后端 + React 前端；PostgreSQL + 向量库；支持主流 LLM 与私有化模型",
        arch=None, aliases=["dify"]),
    "Moodle": dict(url="https://github.com/moodle/moodle",
        role="开源 LMS（课程/考试/证书）",
        stack="PHP 8；数据库 MySQL/PostgreSQL；插件生态丰富",
        arch="form", aliases=["moodle"]),
    "Odoo": dict(url="https://github.com/odoo/odoo",
        role="模块化开源 ERP 套件",
        stack="Python 3 + Odoo 框架；数据库 PostgreSQL",
        arch="admin", aliases=["odoo"]),
    "ERPNext": dict(url="https://github.com/frappe/erpnext",
        role="开源 ERP（制造/贸易/财务）",
        stack="Python 3 + Frappe 框架；数据库 MariaDB；缓存 Redis",
        arch="admin", aliases=["erpnext"]),
    "Snipe-IT": dict(url="https://github.com/grokability/snipe-it",
        role="开源 IT 资产管理（条码标签/领用归还）",
        stack="PHP 8 + Laravel；数据库 MySQL/MariaDB；内置条码/二维码标签打印",
        arch="admin", aliases=["snipe-it", "snipe"]),
    "Cal.com": dict(url="https://github.com/calcom/cal.diy",
        role="开源预约调度（原 cal.com 仓库，现名 cal.diy）",
        stack="Next.js + tRPC + Prisma；数据库 PostgreSQL；支持 CalDAV/视频会议集成",
        arch="booking", aliases=["cal.com", "calcom"]),
    "Metabase": dict(url="https://github.com/metabase/metabase",
        role="开源 BI 看板（业务库直连建模）",
        stack="Clojure 后端 + React 前端；元数据库 PostgreSQL/MySQL；直连各类 SQL 数据源",
        arch="dashboard", aliases=["metabase"]),
    "Apache Superset": dict(url="https://github.com/apache/superset",
        role="开源 BI 可视化平台",
        stack="Python (Flask) + React；元数据库 PostgreSQL/MySQL；对接 Druid/ClickHouse/各类 SQL",
        arch="dashboard", aliases=["superset"]),
    "Apache ECharts": dict(url="https://github.com/apache/echarts",
        role="前端图表库（大屏/看板可视化）",
        stack="纯 JavaScript，框架无关（Vue/React 均有封装）",
        arch="dashboard", aliases=["echarts"]),
    "GLPI": dict(url="https://github.com/glpi-project/glpi",
        role="开源 ITSM（工单 + 资产库存）",
        stack="PHP 8 + 插件体系；数据库 MariaDB/MySQL",
        arch="admin", aliases=["glpi"]),
    "Documenso": dict(url="https://github.com/documenso/documenso",
        role="开源自托管电子签名",
        stack="Next.js + TypeScript；数据库 PostgreSQL；node-signpdf 数字签名，支持自托管证书",
        arch=None, aliases=["documenso"]),
    "Plane": dict(url="https://github.com/makeplane/plane",
        role="开源项目管理（Jira/Linear 替代）",
        stack="Python (Django) 后端 + Next.js 前端；数据库 PostgreSQL；Redis 队列",
        arch="admin", aliases=["plane"]),
    "OpenClinica": dict(url="https://github.com/OpenClinica/OpenClinica",
        role="临床数据采集 EDC（REDCap 的开源替代之一）",
        stack="Java + Tomcat；数据库 PostgreSQL；符合临床数据规范（CDISC）",
        arch="admin", aliases=["openclinica", "redcap 开源替代", "redcap"]),
    "BullMQ": dict(url="https://github.com/taskforcesh/bullmq",
        role="Node.js 队列组件（高并发削峰）",
        stack="Node.js + Redis；支持优先级、重试、限速",
        arch=None, aliases=[]),
    "html5-qrcode": dict(url="https://github.com/mebjas/html5-qrcode",
        role="浏览器扫码组件",
        stack="纯前端 JavaScript，调用摄像头解析一维/二维码",
        arch=None, aliases=[]),
    "signature_pad": dict(url="https://github.com/szimek/signature_pad",
        role="手写签名画板组件",
        stack="纯前端 JavaScript（Canvas），导出 PNG/SVG",
        arch=None, aliases=[]),
    "Leaflet": dict(url="https://github.com/Leaflet/Leaflet",
        role="开源地图组件（配合高德/天地图底图）",
        stack="纯前端 JavaScript；栅格/矢量图层",
        arch=None, aliases=[]),
}

# merge expanded catalog, drop PHP-stack projects, attach assignment keywords
OSS.update(EXTRA_OSS)
OSS = {n: e for n, e in OSS.items() if "php" not in (e["stack"] + " " + e["role"]).lower()}
for _name, _kws in KWS_EXISTING.items():
    if _name in OSS:
        OSS[_name]["kws"] = _kws

# cap per OSS project when assigning primary bases
OSS_CAP = 3

# Generic "XX模板/组件" categories -> implementation guidance
GENERIC = [
    (["门户", "官网", "集市", "社区", "画廊", "展厅", "大厅"],
     ("门户/展示站点", "以 Next.js/Strapi 实现公开门户：栏目管理、检索、SEO 与移动端自适应", None)),
    (["队列"], ("高并发队列", "Redis + BullMQ（Node 系）或 RabbitMQ + 消费者（Java 系），削峰、去重、防超发", "https://github.com/taskforcesh/bullmq")),
    (["表单"], ("动态表单引擎", "字段可视化配置、校验规则、逻辑跳转；低代码底座自带时优先复用", None)),
    (["预约", "空间预约", "叫号"], ("预约/叫号组件", "资源日历 + 冲突检测 + 排队叫号；可复用 Cal.com 的调度内核", None)),
    (["考试", "考务"], ("在线考试组件", "题库组卷、限时作答、自动判分与证书签发；Moodle 可满足大部分场景", None)),
    (["计算", "公式", "CPQ", "报价"], ("公式/报价引擎", "规则与公式后台可配置（建议表达式引擎如 Aviator/expr），结果留痕可复核", None)),
    (["会议"], ("会议管理组件", "报名、议程、签到与纪要归档", None)),
    (["工作流"], ("流程引擎", "BPMN 多级审批：Flowable（Java）或自研状态机，节点可配置", "https://github.com/flowable/flowable-engine")),
    (["小程序"], ("微信小程序端", "微信原生小程序或 Taro 跨端；复用同一套后端 API", None)),
    (["扫码", "核销"], ("扫码/核销组件", "H5 调起摄像头扫码（html5-qrcode）或微信 JSSDK 扫码；核销记录防重", "https://github.com/mebjas/html5-qrcode")),
    (["大屏", "实时屏", "车间大屏"], ("实时大屏", "WebSocket 实时推送 + ECharts 大屏，断线自动重连", "https://github.com/apache/echarts")),
    (["打印"], ("打印组件", "浏览器打印样式 + 标签打印机（TSPL/ZPL）；单据模板可视化配置", None)),
    (["地图"], ("地图组件", "高德/腾讯地图 JS API 或 Leaflet + 天地图；Key 后台可配置", "https://github.com/Leaflet/Leaflet")),
    (["PDF", "文档生成"], ("PDF/单据生成", "服务端模板渲染 PDF：Puppeteer（Node）/ OpenHTMLtoPDF（Java）", None)),
    (["检索"], ("检索组件", "多条件组合检索；数据量大时引入 Meilisearch/Elasticsearch", None)),
    (["权限"], ("权限组件", "RBAC + 数据级权限；敏感操作二次确认与审计日志", None)),
    (["状态机"], ("状态机组件", "单据状态机显式建模，流转动作可配置、可追溯", None)),
    (["硬件接口"], ("硬件接入层", "过磅/温控/门禁等硬件通过网关服务接入，接口抽象、支持模拟数据调试", None)),
    (["网格交互", "SVG"], ("平面图/网格交互", "SVG/Canvas 渲染平面图（展位/铺位/工位/冻存盒），支持点选、缩放与状态着色", None)),
    (["视频批注"], ("视频批注组件", "视频时间轴打点评论（如 Video.js + 自研批注层），支持免登录审阅链接", None)),
    (["视觉"], ("视觉识别", "接入视觉模型（云端 API 或自建）做标签/人脸/缺陷识别，结果人工确认", None)),
    (["电子签"], ("电子签名", "Documenso 自托管电子签，或 signature_pad 手写签名 + 存证", "https://github.com/documenso/documenso")),
    (["算法"], ("规则/算法组件", "抽签、匹配、凑单等规则以可配置策略实现，过程留痕可复核", None)),
    (["证书"], ("证书生成", "模板化生成电子证书，编号防伪、支持扫码验真", None)),
    (["路书"], ("行程/路书生成", "按行程数据一键生成 H5/PDF 路书，模板可配置", None)),
    (["投票", "抽奖"], ("投票/抽奖组件", "实时计票、防刷（设备/IP/账号维度），结果公示", None)),
    (["矩阵"], ("矩阵视图", "技能/资质矩阵视图：行=人员、列=能力项，单元格按等级着色", None)),
    (["组织图"], ("组织架构图", "树形/虚拟组织图组件（如 vue3-org-chart），支持项目制虚线汇报", None)),
    (["数据导入", "脚本"], ("数据导入/脚本", "Excel/CSV 批量导入 + 校验报告；一次性迁移脚本入仓留存", None)),
    (["标注"], ("标注组件", "图片/图纸打点标注（Canvas 自研或 Annotorious），标注层与底图分离", None)),
    (["条码"], ("条码组件", "一维/二维码生成（bwip-js/zxing），按客户格式套打", None)),
    (["门禁"], ("门禁对接", "门禁厂商 SDK/HTTP 接口适配层，放行记录回写台账", None)),
    (["溯源"], ("溯源页", "一物一码：扫码展示批次全链路记录，页面轻量、无登录可访问", None)),
    (["配对"], ("配对组件", "按标签/供需自动配对并生成日程，支持人工调整", None)),
    (["赛事"], ("赛事对阵组件", "报名→分组→淘汰赛对阵图自动生成与公示", None)),
    (["协同"], ("协同编辑", "多人协同（Yjs/WebSocket），版本历史可回溯", None)),
    (["选品"], ("选品组件", "商品/福利池维护 + 员工自选下单 + 汇总导出", None)),
    (["平板"], ("平板终端页", "会议室外平板/门口屏：常驻全屏、定时刷新、远程配置", None)),
    (["工具"], ("轻量工具页", "单页计算/换算工具，参数即时计算、结果可分享", None)),
    (["招聘"], ("招聘组件", "岗位发布、简历收集与进度看板", None)),
    (["账单"], ("账单组件", "账单生成、核销与逾期提醒，支持导出对账", None)),
    (["工单"], ("工单组件", "工单流转：建单、派单、处理、回访与满意度评价", None)),
    (["派车"], ("派车组件", "用车申请、司机调度与路单管理", None)),
    (["H5", "移动端", "移动"], ("移动 H5 端", "移动优先 H5（Vue/React），微信内可用；复用同一后端 API", None)),
    (["模板"], ("定制模块", "按业务规则定制的功能模块，字段与流程可配置", None)),
]

# Domain primary colors (20 domains)
DOMAIN_COLORS = {
    1: "#1E40AF", 2: "#0D9488", 3: "#0891B2", 4: "#334155", 5: "#B45309",
    6: "#92400E", 7: "#0F766E", 8: "#DB2777", 9: "#065F46", 10: "#B91C1C",
    11: "#4D7C0F", 12: "#C026D3", 13: "#7C3AED", 14: "#1F2937", 15: "#0369A1",
    16: "#134E4A", 17: "#4F46E5", 18: "#EA580C", 19: "#E11D48", 20: "#57534E",
}

ARCH_NAMES = {
    "admin": "企业管理后台", "mobile": "移动 H5 应用", "portal": "内容门户",
    "dashboard": "数据看板与大屏", "booking": "预约与日历", "form": "表单与测评",
    "knowledge": "知识库与文档",
}

ARCH_GENERIC_FEATURES = {
    "admin": ["角色权限（RBAC）与菜单级、按钮级权限控制", "操作日志与登录日志，关键动作可追溯",
              "Excel 批量导入导出，导入前校验并生成错误报告", "列表多条件筛选、列显示配置与排序记忆",
              "系统参数与数据字典后台可配置"],
    "mobile": ["微信/手机号验证码一键登录，可选绑定企业微信", "微信订阅消息/短信通知业务进度",
               "表单草稿本地暂存，弱网环境可离线填写后补传", "个人中心：我的提交、我的审批、我的预约"],
    "portal": ["内容后台可视化编辑（CMS），非技术人员可维护", "多栏目导航与全站搜索",
               "SEO 基础：自定义标题/描述、sitemap、分享卡片", "访问统计与热门内容排行"],
    "dashboard": ["数据源连接与定时刷新，支持多数据源汇总", "图表拖拽配置与布局自定义",
                  "指标下钻与图表联动筛选", "看板分享链接与查看权限控制"],
    "booking": ["资源/人员日历维护，支持节假日与例外日", "预约规则配置：时段、容量、提前量、黑名单",
                "预约审核、改期与取消策略可配置", "到场核销/签到，爽约自动记录"],
    "form": ["表单字段拖拽配置，支持逻辑跳转与必填校验", "答卷/评分自动汇总统计与导出",
               "匿名/实名可配置，防重复提交", "微信/链接/二维码多渠道分发"],
    "knowledge": ["文档版本管理与变更对比", "全文检索，结果高亮关键词",
                  "标签与多级目录管理", "阅读权限控制与访问水印"],
}

ARCH_DESIGN_BULLETS = {
    "admin": ["表格是核心载体：默认行高 40px，可切换 32px 紧凑模式；长文本省略并提供悬浮全文",
              "页面遵循「查询区 — 表格区 — 分页区」结构；每屏仅一个实心 primary 主按钮",
              "表单按分组卡片组织，必填项前置，错误提示就地显示在字段下方",
              "侧边导航可折叠，面包屑定位当前位置；正文 14px 保证一屏信息密度"],
    "mobile": ["单手操作：主按钮固定在底部安全区上方，触控目标不小于 44px",
               "一页一事：每屏只完成一个任务，减少跳转与滚动",
               "扫码/打卡等高频操作给出震动或动效即时反馈",
               "弱网场景：骨架屏加载、表单本地暂存、失败可重试"],
    "portal": ["内容为王：首屏突出核心信息与服务入口，一级导航不超过 7 项",
               "正文 16px、行高 1.7，长文阅读舒适；注意中文标点避头尾",
               "卡片式信息组织，卡片内边距不小于 24px，图片统一比例裁切",
               "移动优先的自适应布局，打印样式隐藏导航与装饰"],
    "dashboard": ["深色背景降低长时间观看的视觉疲劳；关键指标数字不小于 36px 并使用等宽数字",
                  "一屏一主题：每块面板只回答一个业务问题，避免图表堆砌",
                  "异常状态用 error 色加图标双重编码，不只依赖颜色",
                  "图表色板顺序固定，文本与背景对比度满足 WCAG AA"],
    "booking": ["日历是首屏主角：空闲/占用/冲突三态用色块加文字双重编码",
                "不可约时段置灰并说明原因（已满/维护/黑名单）",
                "预约流程不超过 3 步：选时段、填信息、得凭证",
                "时区、重复规则与改期政策在确认页清晰展示"],
    "form": ["问题分组呈现并显示进度，长表单支持断点续填",
             "输入框高度不小于 40px，标签置顶，错误就地提示",
             "评分/量表控件触控友好，选项不小于 44px",
             "提交前给摘要确认页，提交后给明确凭证（编号/二维码）"],
    "knowledge": ["阅读优先：正文 16px、行高 1.8，行长控制在 60–80 字符",
                  "目录（TOC）常驻，当前阅读位置高亮",
                  "代码块、表格、引用样式明确区分，代码一键复制",
                  "全局搜索入口可见，结果页高亮关键词"],
}

SYS_DESIGN_RULES = [
    (["大屏"], "大屏按 3 米观看距离设计：标题不小于 28px、关键数字不小于 48px；深底浅字；动效克制并在 5 秒内静止"),
    (["老人", "老年", "适老"], "适老化：正文不小于 18px，按钮不小于 48px，流程不超过 3 步，关键结果支持语音播报"),
    (["抢课", "抽签", "秒杀", "抢购"], "高并发操作页：倒计时居中醒目，按钮防抖并有排队等待态，结果页明确成功或失败原因"),
    (["打印", "胸卡", "标签", "准考证"], "提供 @media print 打印样式：单据按 A4/A5 版式排版，隐藏界面元素，条码清晰可扫"),
    (["地图", "轨迹", "巡线", "巡山"], "地图控件层级低于弹层，聚合点随缩放展开，详情面板侧边展开而非全屏覆盖"),
    (["小程序", "微信"], "遵循微信小程序设计指南：自定义导航栏融入系统样式，授权弹窗先说明用途再请求"),
    (["巡检", "巡查", "盘点", "查寝"], "现场作业界面：戴手套可操作的大按钮（不小于 48px），弱光环境自动深色模式，拍照必传项显著标识"),
    (["考试", "测评"], "答题界面极简无干扰：隐藏全局导航，剩余时间常驻显示，交卷需二次确认"),
    (["双语", "中英文", "多语", "英文", "多币种"], "多语言界面：为英文预留 1.5 倍文本空间，日期、数字与货币格式随语言切换"),
]

# feature elaboration rules: (keywords, elaboration) — first match wins
FEATURE_RULES = [
    (["每年微调", "规则不同", "各异", "多变", "不一致", "差异", "各院不同", "各厂不同", "各家", "字段不同", "科目不同", "口径不同", "费率"],
     "业务规则因单位或年度而异，相关字段、公式与流程必须后台可配置，禁止硬编码，并保留规则版本历史"),
    (["权重", "优先级", "回避", "限制"], "规则参数化配置，支持权重、限制条件与回避规则的灵活组合与随时调整"),
    (["追踪", "跟进", "进度", "监控", "回传", "追溯", "同步", "时间线", "理赔", "定损"], "全周期节点化追踪，状态实时可视化，关键节点自动提醒，超期自动升级"),
    (["审批", "审核", "预审", "评审", "评议", "联审", "签核", "会签", "签发", "审片", "审稿", "审校", "复核", "确权", "认定", "放行"], "线上提交申请，多级审批流程可配置，支持驳回、加签与全程留痕"),
    (["申请", "申报", "申领", "办理"], "在线提交申请单，自动带入申请人信息，办理状态实时可查"),
    (["报名", "名额"], "在线报名，名额与资格条件可配置，结果自动通知"),
    (["投稿"], "在线投稿，材料格式要求可配置，自动进入评审流程"),
    (["验收"], "在线验收：验收项清单化，结论与整改项留痕，支持签字与附件"),
    (["拆解", "拆分"], "按结构拆解为可分配的子项，逐项落实责任人并跟踪完成状态"),
    (["批阅", "批注", "审阅"], "在线批注与评论，批注定位到具体内容，支持回复与解决状态跟踪"),
    (["巡检", "巡查", "点检"], "按周期自动生成巡检计划，移动端执行并拍照留证，异常一键转工单"),
    (["预警", "提醒", "倒计时", "到期", "催办", "催收", "效期", "拦截", "证照", "年审", "告警", "保养"], "阈值与规则可配置，到期或超标自动推送站内/短信/企业微信通知，支持升级机制"),
    (["扫码", "打卡", "核销", "签到", "拍照"], "移动端扫码或拍照完成操作，自动记录时间、操作人，可选 GPS 定位留证"),
    (["大屏", "雷达图", "曲线", "走势图", "排行", "趋势", "热力图"], "图表化展示，支持时间/维度筛选、钻取明细与导出图片"),
    (["看板", "统计", "报表", "汇总", "简报"], "多维度统计看板，指标口径可配置，支持导出 Excel"),
    (["台账", "清单", "记录", "登记", "归档", "留存", "留证", "留痕", "档案", "备案", "交接", "日志"], "结构化台账管理，支持附件上传、关键字检索、批量导入导出与定期归档"),
    (["点赞", "评论"], "内容公开展示并支持点赞/评论互动，带防刷与审核机制"),
    (["公告", "公示", "发布", "展示"], "内容经审核后发布，支持定时上下线、撤回与接收确认统计"),
    (["标签", "画像"], "标签体系后台维护，支持多标签组合筛选与画像分析"),
    (["版本"], "版本化管理，历史版本可回溯、可对比"),
    (["视图", "可视化"], "图形化视图直观展示状态，支持点选查看详情与直接操作"),
    (["整改", "闭环"], "问题—整改—验证闭环管理，超期未改自动升级提醒"),
    (["预约", "预订", "排期", "排班", "档期", "排课", "排钟", "叫号", "轮候", "排团", "订场", "排播", "日历"], "日历视图展示占用情况，提交时自动检测冲突，支持改期与取消策略"),
    (["报价", "计费", "核算", "结算", "算费", "分成", "分润", "提成", "返佣", "返利", "计件", "工资", "费用", "测算", "折价", "计价", "核价", "比例", "系数", "扣", "打款", "汇率", "换算", "对账", "询价", "定价", "折算", "记账", "发放", "控费", "算"], "计算规则与公式后台可配置，自动生成分项明细单据，结果可复核可导出"),
    (["对比", "分析", "试算", "估算"], "多维度对比分析，图表呈现差异，结果支持导出"),
    (["校验", "核对", "比对", "核验", "核查", "齐套", "抽检", "去重"], "自动校验或核对，差异项高亮提示，支持人工确认与例外审批"),
    (["检测", "排查"], "自动检测并生成结果报告，异常项支持人工复核"),
    (["称重", "过磅"], "对接称重或传感设备自动取数，防作弊校验，异常转人工复核"),
    (["检索", "查询", "查重", "筛选"], "多条件组合检索，支持关键字、筛选器与权限内数据范围控制"),
    (["导出", "下载"], "支持按筛选条件导出 Excel/CSV，大数据量异步导出并通知下载"),
    (["证书", "证明", "准考证", "打印", "生成", "报告", "账单", "单据", "报备", "格式", "签署", "电子签", "模板", "确认单"], "按模板自动生成单据，支持批量打印、唯一编号与电子归档"),
    (["考试", "测评", "打分", "评分", "考核", "评比", "投票", "盲审", "评价", "评估", "题库", "组卷", "量表", "定级", "榜"], "在线作答或评分，自动汇总得分、排名与分明细，评分表可配置"),
    (["抽签", "抽取", "匹配", "派单", "分配", "调度", "分组", "拼车", "凑", "认领", "编排", "组队", "编队", "轮排", "轮休", "轮次", "搭配", "指派"], "按可配置规则自动分配或匹配，支持人工调整，过程留痕可复核"),
    (["合同"], "合同模板化管理，关键日期自动提醒，文本与附件统一归档"),
    (["工单", "报修", "维修", "抢单", "接单", "立案", "呼叫", "下单"], "一键建单并按类型自动派单，处理进度实时可查，完工确认与满意度评价"),
    (["简历"], "简历在线收集与解析入库，支持筛选、流转与进度跟踪"),
    (["填报", "上报", "录入", "采集", "收集", "提交", "上传", "抄录", "照片", "传图", "问卷", "需求", "点单"], "表单字段可视化配置，移动端随时填报，支持拍照与附件"),
    (["库存", "领用", "借还", "借用", "入库", "出库", "出入库", "流转", "押金", "调拨", "盘点", "领料", "签收", "补货", "消耗", "计数", "占用"], "库存与状态实时更新，流转全程扫码留痕，支持盘点与对账"),
    (["权限", "分级", "隔离", "匿名", "加密", "脱敏", "敏感"], "细粒度角色权限与数据级隔离，敏感数据加密或脱敏存储"),
    (["积分"], "积分规则可配置，自动入账，积分明细与兑换记录可查"),
    (["回访"], "回访任务自动生成与分配，结果记录并汇总满意度"),
    (["关联"], "与其他业务单据自动关联，双向跳转可查，变更联动提醒"),
    (["自选", "套餐"], "可选项与套餐后台维护，用户在线自选，后台自动汇总"),
    (["冲突"], "提交时自动检测冲突，并给出可用的替代时段或资源建议"),
    (["微信", "小程序", "公众号", "企微", "短信", "邮件", "通知", "推送"], "对接短信、邮件、企业微信/公众号模板消息，关键节点自动触达"),
    (["地图", "GPS", "定位", "轨迹", "路线", "线路"], "地图可视化展示分布与轨迹，支持定位打卡与区域筛选"),
    (["OCR", "识别", "AI", "智能"], "接入 AI 能力做识别、摘要或匹配，结果须人工确认后入库"),
    (["防"], "通过流程校验与权限控制防范风险，关键环节留痕可审计"),
]

TECH_COMMON = [
    "部署：Docker Compose 一键部署，支持私有化/内网环境，数据本地留存",
    "安全：全站 HTTPS，敏感字段加密存储，登录失败锁定，关键操作审计日志",
    "集成：开放 REST API 与 Webhook，便于对接 OA、财务、教务等既有系统",
    "数据：支持 Excel 批量导入导出；数据库每日自动备份并定期恢复演练",
    "性能：常规页面响应小于 1 秒，列表分页查询并建立必要索引",
    "合规：涉及个人信息遵循《个人信息保护法》，最小化收集、可导出可删除",
]

TECH_EXTRA_RULES = [
    (["高并发", "抢课", "抽签", "秒杀", "抢购"], "并发：热点操作（抢课/抽签/报名）经队列削峰，防重复提交，结果幂等"),
    (["缴费", "押金", "收款", "支付", "打款", "返现", "薪酬", "工资", "提成", "返利", "分润", "租金", "赔付"], "资金：涉及收付款对接微信支付/支付宝或线下核销，每笔资金有对账单"),
    (["电子签", "签名", "签署", "知情同意"], "签署：电子签名须带时间戳与签署存证，文件签署后不可篡改"),
    (["过磅", "传感器", "温度", "硬件", "称重", "门禁", "充电桩", "换电柜"], "硬件：设备数据经接入网关采集，接口抽象，支持模拟数据联调与离线缓存"),
    (["大屏", "实时监控"], "实时：关键数据 WebSocket 秒级推送，断线自动重连并补拉"),
    (["地图", "GPS", "定位", "轨迹", "巡线", "巡山"], "地图：底图服务 Key 后台可配置（高德/腾讯/天地图），坐标系统一转换"),
    (["打印", "标签", "胸卡"], "打印：单据与标签模板可视化配置，兼容主流标签打印机"),
    (["OCR", "识别", "AI", "智能"], "AI：模型服务可替换（云 API 或私有化模型），调用有降级与人工兜底"),
    (["微信", "小程序", "公众号", "企微"], "微信生态：小程序/公众号按平台规范备案，消息推送频控防打扰"),
]

# ---------------------------------------------------------------- helpers

def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*rgb)

def mix(c1, c2, t):
    """mix c1 toward c2 by t (0..1)"""
    a, b = hex_to_rgb(c1), hex_to_rgb(c2)
    return rgb_to_hex(tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))

def sanitize(name):
    """System dir name: keep paren content (EDC/CRA...), drop quotes."""
    s = name.replace("（", "").replace("）", "").replace("(", "").replace(")", "")
    s = re.sub(r"[/\\:*?\"<>|“”\"'']", "-", s)
    s = s.replace(" ", "").replace("，", "").replace("、", "")
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s

def sanitize_dom(name):
    """Domain dir name: drop (...) content and slashes entirely."""
    s = re.sub(r"[（(].*?[）)]", "", name)
    s = re.sub(r"[/\\:*?\"<>|“”\"'']", "", s)
    s = s.replace(" ", "").replace("，", "").replace("、", "")
    return s

def kw_in(text, words):
    return any(w in text for w in words)

# ---------------------------------------------------------------- parsing

def parse_source():
    domains = []  # {idx, name, start, end, dir}
    systems = []  # {no, name, pain, base, domain_idx}
    cur = None
    dom_re = re.compile(r"^(\d+)\.\s+(.+?)（(\d+)\s*-\s*(\d+)）\s*$")
    row_re = re.compile(r"^\|\s*(\d+)\s*\|([^|]+)\|([^|]+)\|([^|]+)\|?\s*$")
    for line in SRC.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        m = dom_re.match(line)
        if m:
            cur = dict(idx=int(m.group(1)), name=m.group(2).strip(),
                       start=int(m.group(3)), end=int(m.group(4)))
            domains.append(cur)
            continue
        m = row_re.match(line)
        if m and m.group(2).strip() != "软件/系统名称":
            systems.append(dict(no=int(m.group(1)), name=m.group(2).strip(),
                                pain=m.group(3).strip(), base=m.group(4).strip(),
                                domain_idx=cur["idx"] if cur else 0))
    return domains, systems

# ---------------------------------------------------------------- resolving

ALIASES = []
for _name, _e in OSS.items():
    for _a in _e["aliases"] + [_name.lower()]:
        ALIASES.append((_a, _name))
ALIASES.sort(key=lambda x: -len(x[0]))

def resolve_base(base):
    """Return (oss_rows, generic_rows) for a base string."""
    oss_rows, generic_rows = [], []
    seen = set()
    tokens = re.split(r"[+/、，,]", base)
    for tok in tokens:
        tok = tok.strip()
        if not tok:
            continue
        tok_clean = re.sub(r"[（(].*?[）)]", "", tok).strip()
        low = tok_clean.lower()
        matched = None
        for alias, name in ALIASES:
            if alias and alias in low:
                matched = name
                low = low.replace(alias, "", 1)
                break
        if matched and matched not in seen:
            seen.add(matched)
            oss_rows.append(matched)
        rest = re.sub(r"(改造|二开|轻量版|轻量|移动端|模板|门户版|版|组件)", "", low).strip()
        if rest:
            for kws, (label, guide, url) in GENERIC:
                if kw_in(rest, kws) or kw_in(tok_clean, kws):
                    key = label
                    if key not in {g[0] for g in generic_rows}:
                        generic_rows.append((label, guide, url))
                    break
        elif not matched:
            for kws, (label, guide, url) in GENERIC:
                if kw_in(tok_clean, kws):
                    if label not in {g[0] for g in generic_rows}:
                        generic_rows.append((label, guide, url))
                    break
    # special: REDCap mention -> add note row is handled via OpenClinica alias
    return oss_rows, generic_rows

def assign_bases(systems, domains, cap=OSS_CAP):
    """Assign each system one primary OSS base via keyword scoring, capped per project.

    Deterministic: systems processed in id order; candidates ranked by
    (matched-keyword count desc, remaining quota desc, name asc).
    Fallback: arch-based pool (also capped). Unassigned systems keep old base.
    Preserves the old base's generic component rows on s["_generic_rows"].
    Returns quota left per project."""
    quota = {name: cap for name in OSS}
    for s in sorted(systems, key=lambda x: x["no"]):
        text = s["name"] + s["pain"] + domains[s["domain_idx"] - 1]["name"]
        cands = []
        for name, e in OSS.items():
            kws = e.get("kws") or []
            if not kws:
                continue
            sc = sum(1 for k in kws if k in text)
            if sc:
                cands.append((name, sc))
        cands.sort(key=lambda x: (-x[1], -quota[x[0]], x[0]))
        chosen = None
        for name, sc in cands:
            if quota[name] > 0:
                chosen = name
                quota[name] -= 1
                break
        if not chosen:
            arch_guess = infer_arch(s, [])
            pool = FALLBACK_POOLS.get(arch_guess, FALLBACK_POOLS["admin"])
            for name in pool:
                if quota.get(name, 0) > 0:
                    chosen = name
                    quota[name] -= 1
                    break
        if not chosen:
            # last resort: any admin/None-arch project with quota left, most quota first
            rest = sorted((n for n, e in OSS.items()
                           if e.get("arch") in ("admin", None) and quota[n] > 0),
                          key=lambda n: (-quota[n], n))
            if rest:
                chosen = rest[0]
                quota[chosen] -= 1
        if chosen:
            s["_generic_rows"] = resolve_base(s["base"])[1]
            s["base"] = chosen
    return quota


def infer_arch(row, oss_rows):
    text = row["name"] + row["pain"] + row["base"]
    types = {OSS[o]["arch"] for o in oss_rows if OSS[o]["arch"]}
    if "booking" in types or kw_in(text, ["预约", "排班", "档期", "排课", "排钟", "叫号", "轮候", "排团", "订场", "排播"]):
        return "booking"
    if "dashboard" in types or kw_in(text, ["大屏", "看板", "雷达图", "曲线", "走势图", "热力图"]):
        return "dashboard"
    if "portal" in types or kw_in(text, ["门户", "官网", "展厅", "集市", "大厅", "展示墙", "社区", "溯源", "公示", "照片墙", "打卡墙", "画廊"]):
        return "portal"
    if "form" in types or kw_in(text, ["问卷", "测评", "考试", "投票", "评分表"]):
        return "form"
    if "knowledge" in types or kw_in(text, ["知识库", "文档库", "手册", "术语库", "素材库", "乐谱库"]):
        return "knowledge"
    if kw_in(text, ["H5", "移动端", "小程序", "打卡", "随手拍", "手机端"]):
        return "mobile"
    return "admin"

def gen_features(pain):
    phrases = [p.strip() for p in re.split(r"[、，,；;]", pain) if p.strip()]
    feats = []
    for ph in phrases:
        for kws, elab in FEATURE_RULES:
            if kw_in(ph, kws):
                feats.append((ph, elab))
                break
        else:
            feats.append((ph, "作为核心功能提供，流程与字段可按本单位规则配置"))
    return feats

def gen_tech_extra(row):
    text = row["name"] + row["pain"]
    out = []
    for kws, line in TECH_EXTRA_RULES:
        if kw_in(text, kws):
            out.append(line)
        if len(out) >= 4:
            break
    return out

def gen_design_bullets(row, arch):
    text = row["name"] + row["pain"]
    bullets = list(ARCH_DESIGN_BULLETS[arch])
    extra = [b for kws, b in SYS_DESIGN_RULES if kw_in(text, kws)][:2]
    return extra + bullets

# ---------------------------------------------------------------- design yaml

def design_yaml(sys_name, arch, primary):
    font = "Inter, PingFang SC, Microsoft YaHei, Noto Sans SC, sans-serif"
    mono = "JetBrains Mono, SFMono-Regular, Consolas, monospace"
    pl = mix(primary, "#FFFFFF", 0.88)
    pd = mix(primary, "#000000", 0.15)
    if arch == "dashboard":
        pb = mix(primary, "#FFFFFF", 0.35)
        colors = f'''  background: "#0A0F1E"
  surface: "#131A2E"
  surface-high: "#1B2440"
  on-surface: "#DCE3F5"
  on-surface-variant: "#8C97B8"
  primary: "{pb}"
  primary-source: "{primary}"
  outline: "#2A3350"
  error: "#F2B8B5"
  success: "#7BD88F"'''
        typo = f'''  kpi-number:
    fontFamily: "{mono}"
    fontSize: 36px
    fontWeight: 700
    lineHeight: 1.1
  headline-md:
    fontFamily: "{font}"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.3
  body-md:
    fontFamily: "{font}"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "{font}"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4'''
        comp = f'''  kpi-card:
    backgroundColor: "{{colors.surface}}"
    textColor: "{{colors.on-surface}}"
    rounded: "{{rounded.md}}"
    padding: "{{spacing.card-padding}}"
  alert-banner:
    backgroundColor: "{{colors.surface-high}}"
    textColor: "{{colors.error}}"
    rounded: "{{rounded.md}}"
    padding: 12px'''
    elif arch == "mobile":
        colors = f'''  primary: "{primary}"
  on-primary: "#FFFFFF"
  primary-light: "{pl}"
  background: "#F7F8FA"
  surface: "#FFFFFF"
  on-surface: "#191F28"
  on-surface-variant: "#8590A0"
  outline: "#E5E6EB"
  error: "#D83931"'''
        typo = f'''  headline-md:
    fontFamily: "{font}"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "{font}"
    fontSize: 15px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "{font}"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4
  button-md:
    fontFamily: "{font}"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 1'''
        comp = f'''  button-primary:
    backgroundColor: "{{colors.primary}}"
    textColor: "{{colors.on-primary}}"
    typography: "{{typography.button-md}}"
    rounded: "{{rounded.full}}"
    height: 44px
  list-card:
    backgroundColor: "{{colors.surface}}"
    textColor: "{{colors.on-surface}}"
    rounded: "{{rounded.lg}}"
    padding: "{{spacing.card-padding}}"'''
    elif arch == "portal":
        colors = f'''  primary: "{primary}"
  on-primary: "#FFFFFF"
  primary-dark: "{pd}"
  background: "#FFFFFF"
  surface: "#F7F7F8"
  on-surface: "#1A1C1E"
  on-surface-variant: "#5F6368"
  outline: "#E0E0E0"'''
        typo = f'''  headline-lg:
    fontFamily: "{font}"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.25
  headline-md:
    fontFamily: "{font}"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.35
  body-md:
    fontFamily: "{font}"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.7
  label-sm:
    fontFamily: "{font}"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.4'''
        comp = f'''  nav-link:
    textColor: "{{colors.on-surface}}"
    typography: "{{typography.label-sm}}"
    padding: 8px 16px
  nav-link-active:
    textColor: "{{colors.primary}}"
  card:
    backgroundColor: "{{colors.surface}}"
    rounded: "{{rounded.lg}}"
    padding: "{{spacing.card-padding}}"'''
    elif arch == "booking":
        colors = f'''  primary: "{primary}"
  on-primary: "#FFFFFF"
  primary-light: "{pl}"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
  success: "#2EA121"'''
        typo = f'''  headline-md:
    fontFamily: "{font}"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "{font}"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "{font}"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4'''
        comp = f'''  slot-cell:
    backgroundColor: "{{colors.primary-light}}"
    textColor: "{{colors.primary}}"
    rounded: "{{rounded.sm}}"
    height: 48px
  slot-cell-disabled:
    backgroundColor: "{{colors.background}}"
    textColor: "{{colors.on-surface-variant}}"
  status-chip:
    rounded: "{{rounded.full}}"
    padding: 2px 12px
    typography: "{{typography.label-sm}}"'''
    elif arch == "form":
        colors = f'''  primary: "{primary}"
  on-primary: "#FFFFFF"
  primary-light: "{pl}"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"'''
        typo = f'''  headline-md:
    fontFamily: "{font}"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "{font}"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "{font}"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4'''
        comp = f'''  input-field:
    backgroundColor: "{{colors.surface}}"
    textColor: "{{colors.on-surface}}"
    rounded: "{{rounded.md}}"
    height: 40px
    padding: 0 12px
  input-field-focus:
    backgroundColor: "{{colors.surface}}"
    textColor: "{{colors.on-surface}}"
  button-submit:
    backgroundColor: "{{colors.primary}}"
    textColor: "{{colors.on-primary}}"
    rounded: "{{rounded.md}}"
    height: 40px
    padding: 0 24px'''
    elif arch == "knowledge":
        colors = f'''  primary: "{primary}"
  on-primary: "#FFFFFF"
  background: "#FFFFFF"
  surface: "#F7F7F8"
  on-surface: "#1A1C1E"
  on-surface-variant: "#5F6368"
  outline: "#E0E0E0"'''
        typo = f'''  headline-lg:
    fontFamily: "{font}"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 1.3
  headline-md:
    fontFamily: "{font}"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 1.4
  body-md:
    fontFamily: "{font}"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.8
  code-sm:
    fontFamily: "{mono}"
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.6'''
        comp = f'''  toc-link:
    textColor: "{{colors.on-surface-variant}}"
    typography: "{{typography.body-md}}"
    padding: 4px 12px
  toc-link-active:
    textColor: "{{colors.primary}}"
  callout:
    backgroundColor: "{{colors.surface}}"
    textColor: "{{colors.on-surface}}"
    rounded: "{{rounded.md}}"
    padding: 16px'''
    else:  # admin
        colors = f'''  primary: "{primary}"
  on-primary: "#FFFFFF"
  primary-light: "{pl}"
  primary-dark: "{pd}"
  background: "#F5F6F8"
  surface: "#FFFFFF"
  on-surface: "#1F2329"
  on-surface-variant: "#646A73"
  outline: "#DEE0E3"
  error: "#D83931"
  success: "#2EA121"'''
        typo = f'''  headline-lg:
    fontFamily: "{font}"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 1.4
  headline-md:
    fontFamily: "{font}"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 1.5
  body-md:
    fontFamily: "{font}"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.6
  label-sm:
    fontFamily: "{font}"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.4'''
        comp = f'''  button-primary:
    backgroundColor: "{{colors.primary}}"
    textColor: "{{colors.on-primary}}"
    rounded: "{{rounded.md}}"
    height: 32px
    padding: 0 16px
  button-primary-hover:
    backgroundColor: "{{colors.primary-dark}}"
  data-table-row:
    backgroundColor: "{{colors.surface}}"
    textColor: "{{colors.on-surface}}"
    height: 40px
  data-table-row-hover:
    backgroundColor: "{{colors.primary-light}}"'''
    rounded = '''  sm: 4px
  md: 6px
  lg: 12px
  full: 9999px'''
    if arch == "portal":
        rounded = '''  sm: 4px
  md: 8px
  lg: 16px
  full: 9999px'''
    spacing = '''  unit: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  card-padding: 16px'''
    motion = '''  state-change:
    duration: 100ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 250ms
    delay: 0ms
    timingFunction: "cubic-bezier(0.2, 0, 0, 1)"'''
    return f'''name: "{sys_name} · {ARCH_NAMES[arch]}"
colors:
{colors}
typography:
{typo}
rounded:
{rounded}
spacing:
{spacing}
motion:
{motion}
components:
{comp}'''

# ---------------------------------------------------------------- rendering

def render_prd(row, domains, oss_rows, generic_rows, arch):
    dom = domains[row["domain_idx"] - 1]
    primary = DOMAIN_COLORS[row["domain_idx"]]
    feats = gen_features(row["pain"])
    feat_md = "\n".join(f"- **{p}**：{e}" for p, e in feats)
    gen_md = "\n".join(f"- {g}" for g in ARCH_GENERIC_FEATURES[arch])
    oss_md = "\n".join(
        f"| {o} | {OSS[o]['role']} | {OSS[o]['url']} |" for o in oss_rows)
    gen_rows_md = "\n".join(
        f"| {label}（实现建议） | {guide} | {url or '—'} |"
        for label, guide, url in generic_rows)
    stack_lines = []
    if oss_rows:
        stack_lines.append(f"- 主体底座：{oss_rows[0]} —— {OSS[oss_rows[0]]['stack']}")
        for o in oss_rows[1:]:
            stack_lines.append(f"- 组合组件：{o} —— {OSS[o]['stack']}")
    else:
        stack_lines.append("- 主体底座：按「开源软件地址」一节建议自建（推荐 RuoYi/JeecgBoot 等 Java+Vue 快速开发平台或同类底座起步）")
    mobileish = kw_in(row["name"] + row["pain"] + row["base"], ["H5", "移动端", "小程序", "手机", "打卡", "扫码"])
    if mobileish:
        stack_lines.append("- 移动端：移动优先 H5（Vue/React）或微信小程序，复用同一后端 API")
    stack_lines.append("- 部署：Docker Compose；Nginx 反向代理；附件存储本地 MinIO 或云 OSS")
    stack_md = "\n".join(stack_lines)
    tech = TECH_COMMON + gen_tech_extra(row)
    tech_md = "\n".join(f"- {t}" for t in tech)
    yaml_block = design_yaml(row["name"], arch, primary)
    bullets = gen_design_bullets(row, arch)
    bullets_md = "\n".join(f"- {b}" for b in bullets)
    return f"""# {row['no']}. {row['name']}

| 所属领域 | 推荐开源底座 |
|---|---|
| {dom['idx']:02d} {dom['name']} | {row['base']} |

**核心定制痛点**：{row['pain']}

## 功能清单

### 核心功能

{feat_md}

### 通用管理功能（{ARCH_NAMES[arch]}基线）

{gen_md}

## 开源软件地址

| 软件 | 在本系统中的作用 | 地址 |
|---|---|---|
{oss_md}
{gen_rows_md}

## 技术栈要求

{stack_md}

## 技术要求

{tech_md}

## 设计风格要求

本系统视觉规范遵循 [Google DESIGN.md 格式](https://github.com/google-labs-code/design.md)
（规范原文见 [docs/reference/design-md-spec.md](../../docs/reference/design-md-spec.md)），
完整基线见 [docs/design/{arch}.md](../../docs/design/{arch}.md)（{ARCH_NAMES[arch]}）。
以下为面向本系统的设计令牌，实现时不得偏离：

```yaml
{yaml_block}
```

### 设计要点

{bullets_md}

---

> 本 PRD 由 [tools/build.py](../../tools/build.py) 依据 [data/source.md](../../data/source.md) 生成，可修改源数据后重新生成。
"""

def render_domain_readme(dom, systems):
    rows = "\n".join(
        f"| {s['no']} | [{s['name']}]({s['dir']}/prd.md) | {s['pain']} | {s['base']} |"
        for s in systems)
    return f"""# {dom['idx']:02d}. {dom['name']}

本领域共 {len(systems)} 个系统（序号 {dom['start']}–{dom['end']}）。每个系统一个目录，内含 `prd.md`（功能清单、开源软件地址、技术栈要求、技术要求、设计风格要求）。

| 序号 | 软件/系统 | 核心定制痛点 | 推荐开源底座 |
|---|---|---|---|
{rows}

返回 [总目录](../README.md)
"""

# ---------------------------------------------------------------- main

def main():
    domains, systems = parse_source()
    assert len(systems) == 514, f"expected 514 systems, got {len(systems)}"
    assert len(domains) == 20, f"expected 20 domains, got {len(domains)}"
    assert [s["no"] for s in systems] == list(range(1, 515)), "ids not continuous"

    unmatched = {}
    out = []
    for dom in domains:
        dname = f"{dom['idx']:02d}-{sanitize_dom(dom['name'])}"
        dom["dir"] = dname
        (ROOT / dname).mkdir(exist_ok=True)
    quota = assign_bases(systems, domains)
    for s in systems:
        oss_rows, _ = resolve_base(s["base"])
        generic_rows = s.pop("_generic_rows", resolve_base(s["base"])[1])
        if not oss_rows and not generic_rows:
            unmatched[s["base"]] = unmatched.get(s["base"], 0) + 1
        s["oss"] = oss_rows
        s["generic"] = [g[0] for g in generic_rows]
        arch = infer_arch(s, oss_rows)
        s["arch"] = arch
        s["dir"] = f"{s['no']:03d}-{sanitize(s['name'])}"
        dom = domains[s["domain_idx"] - 1]
        sysdir = ROOT / dom["dir"] / s["dir"]
        sysdir.mkdir(exist_ok=True)
        (sysdir / "prd.md").write_text(
            render_prd(s, domains, oss_rows, generic_rows, arch), encoding="utf-8")
    for dom in domains:
        ds = [s for s in systems if s["domain_idx"] == dom["idx"]]
        assert len(ds) == dom["end"] - dom["start"] + 1, (dom["name"], len(ds))
        (ROOT / dom["dir"] / "README.md").write_text(
            render_domain_readme(dom, ds), encoding="utf-8")
        out.append((dom["idx"], dom["name"], len(ds)))
    (ROOT / "data" / "systems.json").write_text(
        json.dumps({"domains": [{k: d[k] for k in ("idx", "name", "dir", "start", "end")} for d in domains],
                    "systems": systems}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    for idx, name, n in out:
        print(f"  {idx:02d} {name}: {n}")
    print(f"total: {len(systems)} systems, {len(domains)} domains")
    if unmatched:
        print("UNMATCHED BASES:")
        for b, c in unmatched.items():
            print(f"  [{c}] {b}")
    arch_count = {}
    fallback = 0
    for s in systems:
        arch_count[s["arch"]] = arch_count.get(s["arch"], 0) + 1
        for ph in [p.strip() for p in re.split(r"[、，,；;]", s["pain"]) if p.strip()]:
            if not any(kw_in(ph, kws) for kws, _ in FEATURE_RULES):
                fallback += 1
    print("archetypes:", json.dumps(arch_count, ensure_ascii=False))
    print(f"fallback features: {fallback}")
    used = {name: OSS_CAP - left for name, left in quota.items() if left < OSS_CAP}
    top = sorted(used.items(), key=lambda x: -x[1])
    print(f"OSS projects used: {len(used)}, cap: {OSS_CAP}, "
          f"systems with OSS base: {sum(1 for s in systems if s['oss'])}/{len(systems)}")
    print("top usage:", ", ".join(f"{n}×{c}" for n, c in top[:15]))
    over = [(n, c) for n, c in top if c > OSS_CAP]
    assert not over, f"cap violated: {over}"

if __name__ == "__main__":
    main()
