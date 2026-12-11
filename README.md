# app_templates — 中国各行业高定制企业软件 PRD 模板库（514 项）

在中国企业数字化市场中，存在大量「高定制需求、非直接盈利、内部维护痛苦」的长尾企业软件：流程非标、需要频繁微调字段与权限、数据需私有化或低成本托管。买通用 SaaS 改不动，找外包开发动辄几十万且后续维护失控。

这正是 **Replit Agent / Lovable / Bolt / Cursor + 开源底座/垂直模板** 最具颠覆性的切入点。本仓库把 20 个行业共 **514 个高定制软件场景**整理为结构一致的 PRD 模板，每个 PRD 都可直接喂给 AI 编码 Agent 进行二次定制开发。

## 收录标准

- **纳入（AI Agent 定制黄金区）**：流程非标（各家规则不同）、内部支撑或对外服务门户、无直接变现压力、需要频繁微调字段与权限、数据需私有化或低成本托管。
- **排除（标准 SaaS 垄断区）**：餐饮扫码点餐与收银、标准电商微商城、通用财务做账与报税、标准 IM 与基础考勤、标准网约车/外卖平台。

## 仓库结构

```
app_templates/
├── README.md                    ← 本文件
├── 01-高等教育与科研院所/         ← 20 个领域目录
│   ├── README.md                ← 本领域系统清单
│   ├── 001-院系独立门户与师资主页/
│   │   └── prd.md               ← 每个系统一个 PRD
│   └── …
├── 02-K12与职业素质教育/
├── …
├── 20-跨行业通用长尾内部运营系统/
├── docs/
│   ├── DESIGN.md                ← 全库设计基线（DESIGN.md 格式说明）
│   ├── design/                  ← 7 类设计系统基线
│   │   ├── admin.md             ← 企业管理后台
│   │   ├── mobile.md            ← 移动 H5 应用
│   │   ├── portal.md            ← 内容门户
│   │   ├── dashboard.md         ← 数据看板与大屏
│   │   ├── booking.md           ← 预约与日历
│   │   ├── form.md              ← 表单与测评
│   │   └── knowledge.md         ← 知识库与文档
│   └── reference/
│       └── design-md-spec.md    ← Google DESIGN.md 格式规范（参考副本）
├── data/
│   ├── source.md                ← 514 项场景原始清单
│   └── systems.json             ← 结构化数据（含解析后的底座与设计原型）
└── tools/
    └── build.py                 ← PRD 生成器（修改数据后可重新生成全部 PRD）
```

## 领域索引（20 个领域，514 个系统）

| 领域 | 数量 | 序号范围 |
|---|---|---|
| [01 高等教育与科研院所](01-高等教育与科研院所/README.md) | 26 | 1–26 |
| [02 K12 与职业素质教育](02-K12与职业素质教育/README.md) | 25 | 27–51 |
| [03 医疗卫生与大健康](03-医疗卫生与大健康/README.md) | 26 | 52–77 |
| [04 离散制造与工业生产](04-离散制造与工业生产/README.md) | 26 | 78–103 |
| [05 流程工业与能源化工](05-流程工业与能源化工/README.md) | 25 | 104–128 |
| [06 建筑工程与地产物业](06-建筑工程与地产物业/README.md) | 26 | 129–154 |
| [07 物流仓储与供应链](07-物流仓储与供应链/README.md) | 26 | 155–180 |
| [08 零售品牌与电商后端](08-零售品牌与电商后端/README.md) | 26 | 181–206 |
| [09 金融保险与投资机构](09-金融保险与投资机构/README.md) | 26 | 207–232 |
| [10 政务园区与公共事业](10-政务园区与公共事业/README.md) | 26 | 233–258 |
| [11 农业畜牧与食品溯源](11-农业畜牧与食品溯源/README.md) | 25 | 259–283 |
| [12 文旅酒店与会展演艺](12-文旅酒店与会展演艺/README.md) | 26 | 284–309 |
| [13 传媒广告与MCN机构](13-传媒广告与MCN机构/README.md) | 26 | 310–335 |
| [14 律所会计师与专业服务](14-律所会计师与专业服务/README.md) | 26 | 336–361 |
| [15 汽车出行与后市场](15-汽车出行与后市场/README.md) | 26 | 362–387 |
| [16 生物医药与临床CRO](16-生物医药与临床CRO/README.md) | 25 | 388–412 |
| [17 互联网游戏与软件研发内部工具](17-互联网游戏与软件研发内部工具/README.md) | 26 | 413–438 |
| [18 跨境贸易与外贸工厂](18-跨境贸易与外贸工厂/README.md) | 26 | 439–464 |
| [19 公益组织协会与社团](19-公益组织协会与社团/README.md) | 25 | 465–489 |
| [20 跨行业通用长尾内部运营系统](20-跨行业通用长尾内部运营系统/README.md) | 25 | 490–514 |

## 每个 prd.md 包含什么

1. **功能清单** —— 由核心定制痛点展开的核心功能 + 所属设计原型的通用管理功能；
2. **对应的开源软件地址** —— 推荐开源底座的 GitHub 地址（已逐一校验）与其在本系统中的作用，以及「XX 模板」类通用组件的实现建议；
3. **技术栈要求** —— 按推荐底座给出的后端/前端/数据库/移动端/部署组合；
4. **技术要求** —— 私有化部署、安全合规、集成、备份、性能，以及按场景补充的专项要求（高并发队列、资金对账、电子签、硬件接入等）；
5. **设计风格要求** —— 遵循 [Google DESIGN.md 格式](https://github.com/google-labs-code/design.md) 的设计令牌（YAML：色彩/字体/圆角/间距/动效/组件）+ 设计要点，完整基线见 [docs/DESIGN.md](docs/DESIGN.md)。

## 设计风格：DESIGN.md 格式

本库所有 PRD 的设计风格要求都遵循 Google 的 [DESIGN.md](https://github.com/google-labs-code/design.md) 格式规范：**机器可读的设计令牌（YAML）+ 人类可读的设计说明（Markdown）**，让 AI Agent 对设计系统有持久、结构化的理解。

- 全库设计基线与使用方法：[docs/DESIGN.md](docs/DESIGN.md)
- 格式规范原文（Apache 2.0 参考副本）：[docs/reference/design-md-spec.md](docs/reference/design-md-spec.md)
- 7 类设计系统基线：[企业管理后台](docs/design/admin.md)、[移动 H5](docs/design/mobile.md)、[内容门户](docs/design/portal.md)、[数据看板与大屏](docs/design/dashboard.md)、[预约与日历](docs/design/booking.md)、[表单与测评](docs/design/form.md)、[知识库与文档](docs/design/knowledge.md)
- 每个领域有专属主色（`colors.primary`），每个系统从所属原型继承其余令牌。

## 六类核心母模板（落地建议）

如果基于本库打造 AI Agent 定制软件平台，建议按「高频底层模型」而非 500 个独立代码库来抽象。约 90% 的需求可归约为 6 类母模板：

| 母模板 | 覆盖率 | 典型场景 |
|---|---|---|
| 表单 + 状态机 + 审批流 | ~35% | 报修、用印、签证、入驻、申诉 |
| 资源日历 + 冲突检测 + 核销 | ~18% | 仪器、场馆、月台、试驾、排班 |
| 台账 + 效期/阈值预警 + 扫码 | ~20% | 危化品、资产、模具、样本、证照 |
| 公式引擎 + 报价/核算 + PDF 导出 | ~12% | 非标 CPQ、外贸单证、分润、计件 |
| 门户 + 权限隔离 + 检索展示 | ~10% | 院系门户、LP 门户、溯源页、知识库 |
| 可视化平面图/网格交互 | ~5% | 展位图、铺位图、工位图、冻存盒、库位图 |

## 主要开源底座

每个系统的推荐底座由 [tools/oss_catalog.py](tools/oss_catalog.py) 中的 **167 个开源项目**按关键词匹配、并经 `tools/build.py` 以**每个项目最多 5 个系统**的上限打散分配，覆盖 Java/Vue、PHP、Go、.NET、Python、Node.js、Ruby 等主流技术栈（以国内政企常见的 Java+Vue / PHP 选型为主）。

| 底座类别 | 代表开源项目 | 适用场景 |
|---|---|---|
| 国产企业级后台（Java+Vue） | [RuoYi](https://github.com/yangzongzhuan/RuoYi-Vue)、[JeecgBoot](https://github.com/jeecgboot/JeecgBoot)、[芋道](https://github.com/YunaiV/ruoyi-vue-pro)、[Guns](https://github.com/stylefeng/Guns)、[JeeSite](https://github.com/thinkgem/jeesite)、[pig](https://github.com/pig-mesh/pig)、[eladmin](https://github.com/elunez/eladmin) | 政企/高校/国企常见的复杂表单、RBAC 权限、工作流审批 |
| Go / .NET 后台 | [go-admin](https://github.com/go-admin-team/go-admin)、[Gin-Vue-Admin](https://github.com/flipped-aurora/gin-vue-admin)、[ABP Framework](https://github.com/abpframework/abp)、[Orchard Core](https://github.com/OrchardCMS/OrchardCore) | Go/.NET 技术栈团队的管理后台 |
| PHP 产品矩阵 | [WordPress](https://github.com/WordPress/WordPress)、[CRMEB](https://github.com/crmeb/CRMEB)、[Laravel](https://github.com/laravel/laravel)、[ThinkPHP](https://github.com/top-think/think)、[Krayin](https://github.com/krayin/laravel-crm)、[SuiteCRM](https://github.com/salesagility/SuiteCRM) | 门户、商城、CRM、帮助台等成熟 PHP 生态 |
| 无代码/数据中台 | [NocoBase](https://github.com/nocobase/nocobase)、[Directus](https://github.com/directus/directus)、[Baserow](https://github.com/baserow/baserow)、[Teable](https://github.com/teableio/teable) | 多维表格类台账、资产登记、轻量级行业 ERP/CRM |
| 现代全栈模板 | [Next.js](https://github.com/vercel/next.js) + [Supabase](https://github.com/supabase/supabase) + [shadcn/ui](https://github.com/shadcn-ui/ui)、[Refine](https://github.com/refinedev/refine)、[Blitz.js](https://github.com/blitz-js/blitz) | 门户网站、预约系统、评比投票、轻量级外部服务平台 |
| 内部工具生成器 | [Appsmith](https://github.com/appsmithorg/appsmith)、[ToolJet](https://github.com/ToolJet/ToolJet)、[Budibase](https://github.com/Budibase/budibase) | 客服工单台、运营配置后台、数据库直连管理面板 |
| 内容与知识门户 | [Strapi](https://github.com/strapi/strapi)、[Halo](https://github.com/halo-dev/halo)、[Drupal](https://github.com/drupal/drupal)、[BookStack](https://github.com/BookStackApp/BookStack)、[MrDoc](https://github.com/zmister2016/MrDoc)、[DSpace](https://github.com/DSpace/DSpace) | 院系门户、政策库、SOP 手册、机构知识库 |
| 表单/问卷/工作流 | [LimeSurvey](https://github.com/LimeSurvey/LimeSurvey)、[Formbricks](https://github.com/formbricks/formbricks)、[Flowable](https://github.com/flowable/flowable-engine)、[Activiti](https://github.com/Activiti/Activiti)、[Camunda](https://github.com/camunda/camunda-bpm-platform)、[n8n](https://github.com/n8n-io/n8n) | 问卷调研、报名审核、多级审批、BPMN 流程 |
| 教学/考试 | [Moodle](https://github.com/moodle/moodle)、[Chamilo](https://github.com/chamilo/chamilo-lms)、[Sakai](https://github.com/sakaiproject/sakai)、[Open edX](https://github.com/openedx/edx-platform)、[TCExam](https://github.com/tecnickcom/tcexam) | 课程、题库组卷、在线考试、培训认证 |
| 预约/会议/票务 | [Cal.com](https://github.com/calcom/cal.diy)、[Easy!Appointments](https://github.com/alextselegidis/easyappointments)、[MRBS](https://github.com/meeting-room-booking-system/mrbs)、[Indico](https://github.com/indico/indico)、[pretix](https://github.com/pretix/pretix) | 场地预约、学术会议、活动报名售票核销 |
| 医疗/科研 | [OpenMRS](https://github.com/openmrs/openmrs-core)、[OpenClinica](https://github.com/OpenClinica/OpenClinica)、[Senaite](https://github.com/senaite/senaite.core)、[eLabFTW](https://github.com/elabftw/elabftw) | 病历、临床 EDC、LIMS、电子实验记录 |
| 资产/运维/BI | [Snipe-IT](https://github.com/grokability/snipe-it)、[GLPI](https://github.com/glpi-project/glpi)、[Ralph](https://github.com/allegro/ralph)、[DataEase](https://github.com/dataease/dataease)、[JimuReport](https://github.com/jeecgboot/JimuReport)、[Metabase](https://github.com/metabase/metabase) | 资产领用、ITSM、报表与大屏 |
| ERP/财务/HR/CRM | [Odoo](https://github.com/odoo/odoo)、[ERPNext](https://github.com/frappe/erpnext)、[Dolibarr](https://github.com/Dolibarr/dolibarr)、[Frappe HR](https://github.com/frappe/hrms)、[OrangeHRM](https://github.com/orangehrm/orangehrm)、[Twenty](https://github.com/twentyhq/twenty)、[CiviCRM](https://github.com/civicrm/civicrm-core) | 进销存、薪酬考勤、客户与会员管理 |
| 行业垂直套件 | [Koha](https://github.com/Koha-Community/Koha)（图书馆）、[QloApps](https://github.com/Qloapps/QloApps)（酒店）、[TastyIgniter](https://github.com/tastyigniter/TastyIgniter)（餐饮）、[Traccar](https://github.com/traccar/traccar)（车辆定位）、[ThingsBoard](https://github.com/thingsboard/thingsboard)（IoT）、[FISCO BCOS](https://github.com/FISCO-BCOS/FISCO-BCOS)（存证溯源） | 具备行业通用骨架、需深度裁剪与汉化定制的场景 |

完整清单见 [tools/oss_catalog.py](tools/oss_catalog.py)；每个 PRD 的「开源软件地址」一节给出该系统的具体推荐与地址。

## 如何再生成

```bash
# 修改 data/source.md 或 tools/build.py 中的映射/模板后：
python tools/build.py
```

生成器会解析 `data/source.md`，重建全部领域目录、514 个 `prd.md`、各领域 `README.md` 与 `data/systems.json`。

## 许可证

- 文档内容（PRD、设计基线）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)
- `tools/` 下脚本：MIT
- `docs/reference/design-md-spec.md` 为 Google 原文参考副本，Apache 2.0，版权归原仓库所有
