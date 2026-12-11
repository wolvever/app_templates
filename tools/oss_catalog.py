#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Expanded OSS catalog for app_templates PRD generation.
Each entry: name -> (url, role, stack, arch, aliases, kws)
- kws: keywords matched against 系统名+痛点+领域名 for assignment scoring.
Assignment logic lives in build.py (cap per project)."""

# ---- Java 企业级快速开发平台（国内政企常见选型）--------------------------------
_JAVA = {
    "RuoYi-Cloud": ("https://github.com/yangzongzhuan/RuoYi-Cloud", "微服务版后台脚手架（Spring Cloud）",
        "Spring Cloud + Spring Boot + Vue2 + Element UI；Nacos 注册配置；MySQL + Redis", "admin",
        ["ruoyi-cloud"], ["微服务", "中台", "多系统"]),
    "Guns": ("https://github.com/stylefeng/Guns", "Java 快速开发平台（后台脚手架）",
        "Spring Boot + Vue + Element UI；MySQL；内置代码生成", "admin",
        ["guns"], ["后台", "快速开发", "权限"]),
    "JeeSite": ("https://github.com/thinkgem/jeesite", "Java EE 快速开发平台",
        "Spring Boot + Beetl 模板 + 代码生成；MySQL/Oracle；前后端一体", "admin",
        ["jeesite"], ["政务", "台账", "快速开发"]),
    "pig": ("https://github.com/pig-mesh/pig", "Spring Cloud 微服务脚手架",
        "Spring Cloud + Spring Boot + Vue3 + Element Plus；MySQL + Redis；Sa-Token 权限", "admin",
        ["pig", "pigx"], ["微服务", "权限", "多租户"]),
    "lamp-cloud": ("https://github.com/zuihou/lamp-cloud", "Spring Cloud 中后台脚手架",
        "Spring Cloud + Vue3；MySQL + Redis；SaaS 多租户", "admin",
        ["lamp"], ["微服务", "多租户", "SaaS"]),
    "eladmin": ("https://github.com/elunez/eladmin", "Java 后台管理脚手架",
        "Spring Boot + JPA + Vue2 + Element UI；MySQL + Redis", "admin",
        ["eladmin"], ["后台", "权限", "监控"]),
    "RuoYi-Vue-Plus": ("https://github.com/dromara/RuoYi-Vue-Plus", "RuoYi 增强版脚手架（dromara）",
        "Spring Boot + MyBatis-Plus + Vue3；MySQL + Redis；Sa-Token", "admin",
        ["ruoyi-vue-plus"], ["后台", "增强", "权限"]),
    "SpringBlade": ("https://github.com/chillzhuang/SpringBlade", "Spring Cloud 商业级脚手架",
        "Spring Cloud + Spring Boot + Vue/React 前端可选；MySQL + Redis", "admin",
        ["springblade", "blade"], ["微服务", "中台"]),
    "zheng": ("https://github.com/shuzheng/zheng", "Java 分布式快速开发平台",
        "Spring + Spring MVC + MyBatis + Vue；Dubbo 可选；MySQL + Redis", "admin",
        ["zheng"], ["分布式", "快速开发"]),
}

# ---- Go / .NET 后台 -----------------------------------------------------------
_GO_NET = {
    "go-admin": ("https://github.com/go-admin-team/go-admin", "Golang 后台管理脚手架",
        "Go + Gin + GORM；前端 Vue2/3 + Element；MySQL；Casbin 权限", "admin",
        ["go-admin"], ["golang", "后台", "权限"]),
    "Gin-Vue-Admin": ("https://github.com/flipped-aurora/gin-vue-admin", "Golang 全栈后台脚手架",
        "Go + Gin + GORM + Vue3 + Element Plus；MySQL + Redis；JWT + Casbin", "admin",
        ["gin-vue-admin", "gva"], ["golang", "全栈", "后台"]),
    "ABP Framework": ("https://github.com/abpframework/abp", ".NET 企业级应用框架",
        "C# + ASP.NET Core + EF Core；前端 Angular/Blazor/Vue 可选；SQL Server/PostgreSQL/MySQL", "admin",
        ["abp"], [".net", "csharp", "企业框架"]),
    "eShop": ("https://github.com/dotnet/eShop", ".NET 微服务参考应用",
        "C# + ASP.NET Core + 微服务参考架构；SQL Server；Blazor/React 前端", "admin",
        ["eshop"], [".net", "微服务"]),
    "Orchard Core": ("https://github.com/OrchardCMS/OrchardCore", ".NET 模块化 CMS/应用框架",
        "C# + ASP.NET Core；模块化 CMS + 应用框架；SQL Server/SQLite/PostgreSQL", "portal",
        ["orchard"], [".net", "cms", "门户"]),
    "nopCommerce": ("https://github.com/nopSolutions/nopCommerce", ".NET 开源商城",
        "C# + ASP.NET Core + EF Core；SQL Server；插件体系", "admin",
        ["nopcommerce"], [".net", "商城", "电商"]),
}

# ---- PHP 框架与电商产品 --------------------------------------------------------
_PHP = {
    "ThinkPHP": ("https://github.com/top-think/think", "国产 PHP 开发框架",
        "PHP 8 + ThinkPHP 8；MVC + ORM；配合 Vue/Element 做管理端", "admin",
        ["thinkphp", "tp"], ["php", "国产框架"]),
    "Laravel": ("https://github.com/laravel/laravel", "PHP 主流开发框架",
        "PHP 8 + Laravel 11；Eloquent ORM + Blade；MySQL/PostgreSQL；队列/任务调度内置", "admin",
        ["laravel"], ["php", "框架"]),
    "CRMEB": ("https://github.com/crmeb/CRMEB", "国产开源商城系统（PHP）",
        "PHP + ThinkPHP + Vue；MySQL + Redis；公众号/小程序/H5/APP 多端商城", "admin",
        ["crmeb"], ["商城", "电商", "小程序商城", "秒杀", "分销"]),
    "likeshop": ("https://gitee.com/likeshop/likeshop", "国产开源商城系统（PHP，Gitee）",
        "PHP + ThinkPHP + Vue；MySQL；单商户/多商户/社区团购版本", "admin",
        ["likeshop"], ["商城", "电商", "团购"]),
    "Fecmall": ("https://github.com/fecshop/yii2_fecshop", "开源电商系统（Yii2）",
        "PHP + Yii2；MySQL + Redis + MongoDB；多语言跨境商城", "admin",
        ["fecmall", "fecshop"], ["电商", "跨境", "商城"]),
    "Bagisto": ("https://github.com/bagisto/bagisto", "Laravel 开源商城",
        "PHP + Laravel + Vue；MySQL；多商户/多库存/多渠道", "admin",
        ["bagisto"], ["商城", "电商"]),
    "PrestaShop": ("https://github.com/PrestaShop/PrestaShop", "国际主流开源商城（PHP）",
        "PHP 8 + Symfony；MySQL；主题与模块生态成熟", "admin",
        ["prestashop"], ["商城", "电商", "跨境"]),
    "Sylius": ("https://github.com/Sylius/Sylius", "Symfony 电商平台",
        "PHP 8 + Symfony + API Platform；MySQL/PostgreSQL；无头 API 优先", "admin",
        ["sylius"], ["电商", "无头电商"]),
    "Solidus": ("https://github.com/solidusio/solidus", "Ruby 电商平台",
        "Ruby on Rails；PostgreSQL；API 优先可定制", "admin",
        ["solidus"], ["电商", "ruby"]),
}

# ---- 门户/CMS/静态站 ------------------------------------------------------------
_PORTAL = {
    "WordPress": ("https://github.com/WordPress/WordPress", "全球最流行 CMS",
        "PHP 8 + MySQL/MariaDB；主题与插件生态极大；REST API 可做无头", "portal",
        ["wordpress", "wp"], ["官网", "门户", "博客", "资讯", "栏目"]),
    "Halo": ("https://github.com/halo-dev/halo", "国产开源建站工具（Java）",
        "Java 17 + Spring Boot + Vue3 管理端；H2/MySQL/PostgreSQL；主题插件生态", "portal",
        ["halo"], ["官网", "门户", "博客", "栏目", "国产"]),
    "Typecho": ("https://github.com/typecho/typecho", "轻量国产博客/CMS（PHP）",
        "PHP 7/8 + MySQL/SQLite；轻量主题插件体系", "portal",
        ["typecho"], ["博客", "轻量门户", "资讯"]),
    "Ghost": ("https://github.com/TryGhost/Ghost", "现代内容发布平台",
        "Node.js 18+ + Ember 管理端；MySQL/SQLite；会员订阅与邮件通讯内置", "portal",
        ["ghost"], ["博客", "资讯", "订阅", "期刊"]),
    "Grav": ("https://github.com/getgrav/grav", " flat-file CMS（PHP，免数据库）",
        "PHP 8 + 文件存储；Markdown 内容；插件主题体系", "portal",
        ["grav"], ["门户", "文档站", "轻量"]),
    "Joomla": ("https://github.com/joomla/joomla-cms", "老牌企业级 CMS",
        "PHP 8 + MySQL/PostgreSQL；多语言、ACL 权限；模板生态成熟", "portal",
        ["joomla"], ["门户", "多语言", "机构网站"]),
    "Drupal": ("https://github.com/drupal/drupal", "企业级 CMS（复杂内容建模）",
        "PHP 8 + Symfony 组件；MySQL/PostgreSQL；字段化内容建模 + 细粒度权限", "portal",
        ["drupal"], ["门户", "内容建模", "多语言", "高校网站"]),
    "Hexo": ("https://github.com/hexojs/hexo", "静态博客/文档站生成器（Node）",
        "Node.js + Markdown 渲染静态站；主题丰富；可配 CI 自动发布", "portal",
        ["hexo"], ["静态站", "博客", "文档站"]),
    "VuePress": ("https://github.com/vuejs/vuepress", "Vue 驱动的静态文档站",
        "Vue + Markdown；适合规范/手册类站点", "portal",
        ["vuepress"], ["文档站", "手册", "规范"]),
    "Docsify": ("https://github.com/docsifyjs/docsify", "运行时渲染的文档站（无构建）",
        "纯前端 JS 直接渲染 Markdown；零构建、可挂任意静态托管", "portal",
        ["docsify"], ["文档站", "手册", "指南"]),
    "Docusaurus": ("https://github.com/facebook/docusaurus", "Meta 开源文档/门户站框架",
        "React + MDX；版本化文档 + 博客 + i18n", "portal",
        ["docusaurus"], ["文档站", "开发者门户", "多语言"]),
    "Astro": ("https://github.com/withastro/astro", "内容优先的现代站点框架",
        " islands 架构 + 任意 UI 框架组件；SSG 为主，可 SSR", "portal",
        ["astro"], ["官网", "内容站", "SEO"]),
    "Hugo": ("https://github.com/gohugoio/hugo", "Go 静态站点生成器（极快）",
        "Go 单二进制 + Markdown；毫秒级构建；主题丰富", "portal",
        ["hugo"], ["静态站", "门户", "文档站"]),
}

# ---- 知识库/文档 ----------------------------------------------------------------
_KNOWLEDGE = {
    "BookStack": ("https://github.com/BookStackApp/BookStack", "结构化知识库（书架-章节-页）",
        "PHP + Laravel；MySQL/MariaDB；所见即所得 + Markdown 编辑器；权限到书架", "knowledge",
        ["bookstack"], ["知识库", "手册", "文档", "制度"]),
    "DokuWiki": ("https://github.com/splitbrain/dokuwiki", "免数据库 Wiki（PHP 文件存储）",
        "PHP + 纯文本文件存储；插件模板生态；ACL 权限", "knowledge",
        ["dokuwiki"], ["wiki", "知识库", "免数据库"]),
    "MediaWiki": ("https://github.com/wikimedia/mediawiki", "维基百科同款 Wiki 引擎",
        "PHP 8 + MySQL/MariaDB；模板/分类/版本体系成熟；扩展丰富", "knowledge",
        ["mediawiki"], ["wiki", "百科", "术语"]),
    "MrDoc": ("https://github.com/zmister2016/MrDoc", "国产觅道文档（Python）",
        "Python + Django；SQLite/MySQL；Markdown 文集 + 附件 + 权限", "knowledge",
        ["mrdoc", "觅道"], ["知识库", "文档", "国产", "markdown"]),
}

# ---- 社区/论坛 ------------------------------------------------------------------
_COMMUNITY = {
    "DiscuzX": ("https://gitee.com/ComsenzDiscuz/DiscuzX", "国产经典论坛系统（PHP，Gitee）",
        "PHP 7/8 + MySQL；版块/积分/用户组体系成熟", "portal",
        ["discuz"], ["论坛", "社区", "版块"]),
    "Flarum": ("https://github.com/flarum/flarum", "现代轻论坛（PHP）",
        "PHP + Laravel 组件 + Mithril.js 前端；MySQL；扩展体系", "portal",
        ["flarum"], ["论坛", "社区", "讨论"]),
    "NodeBB": ("https://github.com/NodeBB/NodeBB", "Node.js 现代论坛",
        "Node.js + Redis/MongoDB/PostgreSQL；实时帖子流；插件体系", "portal",
        ["nodebb"], ["论坛", "社区", "实时"]),
}

# ---- 工单/客服/IM ----------------------------------------------------------------
_HELPDESK = {
    "Zammad": ("https://github.com/zammad/zammad", "开源客服工单平台",
        "Ruby on Rails + Vue 前端；PostgreSQL + Elasticsearch；全渠道工单", "admin",
        ["zammad"], ["工单", "客服", "报修", "投诉"]),
    "osTicket": ("https://github.com/osTicket/osTicket", "经典开源工单系统（PHP）",
        "PHP 8 + MySQL；邮件取票 + SLA + 知识库", "admin",
        ["osticket"], ["工单", "报修", "客服"]),
    "UVdesk": ("https://github.com/uvdesk/community-skeleton", "开源帮助台（Symfony）",
        "PHP + Symfony + Vue；MySQL；多渠道工单 + 知识库", "admin",
        ["uvdesk"], ["工单", "客服", "帮助台"]),
    "FreeScout": ("https://github.com/freescout-help-desk/freescout", "轻量共享收件箱/帮助台（PHP）",
        "PHP + Laravel；MySQL；共享邮箱工单 + 模块扩展", "admin",
        ["freescout"], ["工单", "收件箱", "客服"]),
    "Chatwoot": ("https://github.com/chatwoot/chatwoot", "开源全渠道客服/在线会话",
        "Ruby on Rails + Vue；PostgreSQL + Redis；网页/微信/邮件/社交渠道接入", "admin",
        ["chatwoot"], ["在线客服", "会话", "咨询", "全渠道"]),
    "Rocket.Chat": ("https://github.com/RocketChat/Rocket.Chat", "开源自托管团队 IM",
        "Node.js + Meteor + React；MongoDB；频道/私聊/音视频/应用市场", "admin",
        ["rocket.chat", "rocketchat"], ["即时通讯", "IM", "聊天", "内部沟通"]),
    "Mattermost": ("https://github.com/mattermost/mattermost", "开源团队 IM（Go，Slack 替代）",
        "Go 服务端 + React 前端；PostgreSQL/MySQL；频道/机器人/插件", "admin",
        ["mattermost"], ["即时通讯", "IM", "协作"]),
    "Zulip": ("https://github.com/zulip/zulip", "话题式团队 IM（Python）",
        "Python + Django + React；PostgreSQL + Redis + RabbitMQ；流-话题双维度", "admin",
        ["zulip"], ["即时通讯", "IM", "话题"]),
}

# ---- 预约/会议/活动/票务 ----------------------------------------------------------
_BOOKING = {
    "Easy!Appointments": ("https://github.com/alextselegidis/easyappointments", "开源预约排期系统（PHP）",
        "PHP + CodeIgniter；MySQL；服务/人员日历 + 客户自助预约 + 提醒", "booking",
        ["easyappointments"], ["预约", "排班", "挂号", "咨询预约"]),
    "MRBS": ("https://github.com/meeting-room-booking-system/mrbs", "会议室预约系统（PHP）",
        "PHP + MySQL/PostgreSQL；房间日历 + 冲突检测 + 周期预约", "booking",
        ["mrbs"], ["会议室", "教室", "场馆", "场地预约", "借用"]),
    "Indico": ("https://github.com/indico/indico", "CERN 开源会议/活动管理平台（Python）",
        "Python + Flask + React；PostgreSQL + Redis；会议/议程/摘要评审/注册签到", "admin",
        ["indico"], ["会议", "学术会议", "活动", "议程", "征稿", "评审"]),
    "OSEM": ("https://github.com/openSUSE/osem", "开源会议管理系统（Ruby）",
        "Ruby on Rails；MySQL/PostgreSQL；CFP 征稿/日程/票务", "admin",
        ["osem"], ["会议", "征稿", "日程"]),
    "eventyay": ("https://github.com/fossasia/eventyay", "开源活动票务与会议平台",
        "Python + Django；PostgreSQL；票务 + 议程 + 视频三合一", "admin",
        ["eventyay"], ["活动", "票务", "报名", "会议"]),
    "pretix": ("https://github.com/pretix/pretix", "开源售票/报名系统（Python）",
        "Python + Django + Vue 组件；PostgreSQL + Redis；票种/配额/验票/发票", "admin",
        ["pretix"], ["报名", "售票", "票务", "验票", "签到"]),
    "alf.io": ("https://github.com/alfio-event/alf.io", "开源活动票务与现场核销（Java）",
        "Java + Spring Boot + Angular；PostgreSQL；售票/发票/现场扫码验票", "admin",
        ["alf.io"], ["票务", "验票", "活动"]),
    "Attendize": ("https://github.com/Attendize/Attendize", "开源活动票务（PHP）",
        "PHP + Laravel；MySQL；活动页 + 售票 + 签到 App", "admin",
        ["attendize"], ["活动", "票务", "报名"]),
}

# ---- 教学/LMS/考试 -----------------------------------------------------------------
_LMS = {
    "Chamilo": ("https://github.com/chamilo/chamilo-lms", "开源 LMS（PHP，轻量易用）",
        "PHP 8 + MySQL/MariaDB；课程/测验/证书/班级管理", "form",
        ["chamilo"], ["课程", "培训", "考试", "学习"]),
    "Sakai": ("https://github.com/sakaiproject/sakai", "高校开源教学平台（Java）",
        "Java + Tomcat；MySQL/Oracle；课程站点/作业/测验/成绩册", "form",
        ["sakai"], ["课程", "教学", "高校", "作业", "考试"]),
    "Open edX": ("https://github.com/openedx/edx-platform", "慕课平台（Python）",
        "Python + Django；MySQL + MongoDB + Elasticsearch；课程/视频/作业/证书", "form",
        ["openedx", "edx"], ["慕课", "在线课程", "公开课", "培训"]),
    "ILIAS": ("https://github.com/ILIAS-eLearning/ILIAS", "德国高校常用 LMS（PHP）",
        "PHP 8 + MySQL/MariaDB；课程/测验/调查/SCORM", "form",
        ["ilias"], ["课程", "考试", "学习"]),
    "Forma LMS": ("https://github.com/formalms/formalms", "企业培训 LMS（PHP）",
        "PHP + MySQL；课程/教室培训混合/证书/报表", "form",
        ["formalms", "forma"], ["培训", "课程", "企业大学"]),
    "TCExam": ("https://github.com/tecnickcom/tcexam", "开源在线考试系统（PHP）",
        "PHP + MySQL/PostgreSQL；题库/组卷/限时考试/自动判分/成绩导出", "form",
        ["tcexam"], ["考试", "题库", "组卷", "测评", "答题"]),
}

# ---- 医疗/科研 ---------------------------------------------------------------------
_MEDICAL = {
    "OpenMRS": ("https://github.com/openmrs/openmrs-core", "开源电子病历平台（Java）",
        "Java + Spring + Hibernate；MySQL/MariaDB/PostgreSQL；模块化扩展 + REST API", "admin",
        ["openmrs"], ["病历", "患者", "诊疗", "随访"]),
    "Open Hospital": ("https://github.com/informatici/openhospital-gui", "开源医院信息系统（Java）",
        "Java Swing/JavaFX 客户端 + Spring 服务端；MySQL；住院/药房/检验/账单", "admin",
        ["openhospital"], ["医院", "住院", "药房", "门诊"]),
    "LibreHealth EHR": ("https://github.com/LibreHealthIO/lh-ehr", "开源电子健康档案（PHP）",
        "PHP + MySQL/MariaDB；病历/预约/账单/处方", "admin",
        ["librehealth"], ["病历", "健康档案", "处方"]),
    "Senaite": ("https://github.com/senaite/senaite.core", "开源 LIMS 实验室信息管理（Python）",
        "Python + Plone/Zope；PostgreSQL 可选；样品流转/分析/报告/质控", "admin",
        ["senaite", "bika", "lims"], ["实验室", "LIMS", "样品", "检测", "检验"]),
    "eLabFTW": ("https://github.com/elabftw/elabftw", "开源电子实验记录本 ELN（PHP）",
        "PHP + MySQL；实验记录/试剂库存/时间戳存证/团队协作", "knowledge",
        ["elabftw", "eln"], ["实验记录", "ELN", "科研记录", "试剂"]),
}

# ---- 图书馆/档案/馆藏 -----------------------------------------------------------------
_LIBRARY = {
    "Koha": ("https://github.com/Koha-Community/Koha", "国际主流开源图书馆管理系统（ILS）",
        "Perl + MySQL/MariaDB + Zebra/Elasticsearch；MARC 编目/流通/OPAC", "admin",
        ["koha"], ["图书馆", "借阅", "编目", "馆藏", "还书"]),
    "SLiMS": ("https://github.com/slims/slims9_bulian", "开源图书馆系统（PHP，东南亚主流）",
        "PHP + MySQL/MariaDB；编目/流通/会员/OPAC", "admin",
        ["slims"], ["图书馆", "借阅", "馆藏"]),
    "Omeka": ("https://github.com/omeka/Omeka", "数字馆藏/特藏展示平台（PHP）",
        "PHP + Zend + MySQL；Dublin Core 元数据；展览/藏品/档案展示", "portal",
        ["omeka"], ["特藏", "档案", "馆藏", "展览", "古籍"]),
    "DSpace": ("https://github.com/DSpace/DSpace", "机构知识库/学位论文库（Java）",
        "Java + Spring + Angular 前端；PostgreSQL + Solr；提交/审核/长期保存/OAI-PMH", "knowledge",
        ["dspace"], ["论文库", "机构库", "学位论文", "成果库", "预印本"]),
}

# ---- 会员/校友/协会 -------------------------------------------------------------------
_MEMBERSHIP = {
    "CiviCRM": ("https://github.com/civicrm/civicrm-core", "开源会员/捐赠/活动 CRM（PHP）",
        "PHP + MySQL/MariaDB；可嵌入 WordPress/Drupal/Joomla；联系人/捐赠/邮件/活动", "admin",
        ["civicrm"], ["校友", "会员", "捐赠", "协会", "基金会"]),
    "Tendenci": ("https://github.com/tendenci/tendenci", "协会/校友会管理系统（Python）",
        "Python + Django；PostgreSQL；会员/活动/账单/内容站一体", "admin",
        ["tendenci"], ["校友会", "协会", "会员", "活动"]),
    "Galette": ("https://github.com/galette/galette", "轻量协会会员管理（PHP）",
        "PHP + MySQL/PostgreSQL；会员/会费/卡片/邮件", "admin",
        ["galette"], ["会员", "会费", "协会"]),
    "Admidio": ("https://github.com/Admidio/admidio", "社团/组织会员管理（PHP）",
        "PHP + MySQL；成员/角色/活动/名单/消息", "admin",
        ["admidio"], ["社团", "会员", "组织", "名单"]),
}

# ---- HR/考勤/工时 ----------------------------------------------------------------------
_HR = {
    "OrangeHRM": ("https://github.com/orangehrm/orangehrm", "开源人力资源管理（PHP）",
        "PHP + Symfony + Vue；MySQL/MariaDB；人事/考勤/休假/绩效/招聘", "admin",
        ["orangehrm"], ["人事", "考勤", "请假", "绩效", "HR"]),
    "IceHrm": ("https://github.com/gamonoid/icehrm", "开源 HRM（PHP）",
        "PHP + MySQL；员工/考勤/薪酬/招聘/培训", "admin",
        ["icehrm"], ["人事", "薪酬", "考勤"]),
    "Frappe HR": ("https://github.com/frappe/hrms", "开源 HR 与薪酬（Python/Frappe）",
        "Python + Frappe + Vue；MariaDB + Redis；人事/考勤/薪资/报销/绩效", "admin",
        ["frappe hr", "hrms"], ["人事", "薪酬", "报销", "考勤"]),
    "Horilla": ("https://github.com/horilla-opensource/horilla", "开源 HRMS（Python/Django）",
        "Python + Django；PostgreSQL/MySQL；组织/考勤/绩效/招聘/资产", "admin",
        ["horilla"], ["人事", "绩效", "招聘"]),
    "Kimai": ("https://github.com/kimai/kimai", "开源工时记录与统计（PHP）",
        "PHP + Symfony + Vue；MySQL/MariaDB/SQLite；工时/项目/客户/导出/发票", "admin",
        ["kimai"], ["工时", "考勤", "工作量", "统计"]),
}

# ---- CRM/营销/招聘 ----------------------------------------------------------------------
_CRM = {
    "Twenty": ("https://github.com/twentyhq/twenty", "现代开源 CRM（Node/TS）",
        "TypeScript + NestJS + React；PostgreSQL；联系人/商机/任务/邮件同步", "admin",
        ["twenty"], ["CRM", "客户", "商机", "跟进"]),
    "Huly": ("https://github.com/hcengineering/platform", "开源一体化工作平台（项目+CRM+聊天）",
        "TypeScript + Svelte + MongoDB；项目/issue/CRM/聊天/虚拟办公室", "admin",
        ["huly"], ["项目管理", "CRM", "协作"]),
    "Krayin": ("https://github.com/krayin/laravel-crm", "Laravel 开源 CRM（PHP）",
        "PHP + Laravel + Vue；MySQL；线索/商机/报价/活动/邮件", "admin",
        ["krayin"], ["CRM", "线索", "商机", "客户"]),
    "SuiteCRM": ("https://github.com/salesagility/SuiteCRM", "老牌开源 CRM（PHP）",
        "PHP 8 + SugarCRM 血统；MySQL/MariaDB；销售/营销/服务/工作流", "admin",
        ["suitecrm"], ["CRM", "客户", "销售"]),
    "Dolibarr": ("https://github.com/Dolibarr/dolibarr", "开源 ERP/CRM 一体（PHP）",
        "PHP 8 + MySQL/MariaDB/PostgreSQL；CRM/发票/库存/项目/会计模块化", "admin",
        ["dolibarr"], ["ERP", "CRM", "发票", "小企业"]),
    "Mautic": ("https://github.com/mautic/mautic", "开源营销自动化（PHP）",
        "PHP + Symfony + MySQL；邮件营销/落地页/线索评分/活动流", "admin",
        ["mautic"], ["营销", "邮件营销", "线索", "触达"]),
    "OpenCATS": ("https://github.com/opencats/OpenCATS", "开源招聘 ATS（PHP）",
        "PHP + MySQL；职位/简历/候选人管道/面试", "admin",
        ["opencats", "ats"], ["招聘", "简历", "候选人", "职位"]),
}

# ---- 财务/预算/报销 ----------------------------------------------------------------------
_FINANCE = {
    "Firefly III": ("https://github.com/firefly-iii/firefly-iii", "开源个人/部门财务管理（PHP）",
        "PHP + Laravel + Vue；MySQL/PostgreSQL/SQLite；账户/预算/报表/规则", "admin",
        ["firefly"], ["财务", "预算", "记账", "报销"]),
    "Akaunting": ("https://github.com/akaunting/akaunting", "开源在线会计（PHP）",
        "PHP + Laravel + Vue；MySQL；发票/账单/费用/报表/多公司", "admin",
        ["akaunting"], ["会计", "发票", "记账", "账单"]),
    "Invoice Ninja": ("https://github.com/invoiceninja/invoiceninja", "开源发票与费用管理（PHP）",
        "PHP + Laravel + React/Flutter；MySQL；发票/报价/支付/费用报销", "admin",
        ["invoice ninja"], ["发票", "报销", "费用", "报价"]),
    "Actual": ("https://github.com/actualbudget/actual", "开源本地优先预算工具（Node）",
        "Node.js + React + SQLite（本地优先同步）；预算/账户/报表", "admin",
        ["actual"], ["预算", "记账"]),
    "Maybe": ("https://github.com/maybe-finance/maybe", "开源个人财富/预算管理（Ruby）",
        "Ruby on Rails + Hotwire；PostgreSQL；账户/净资产/预算", "admin",
        ["maybe"], ["预算", "资产", "记账"]),
}

# ---- 资产/运维/监控 -----------------------------------------------------------------------
_OPS = {
    "Ralph": ("https://github.com/allegro/ralph", "开源 DCIM/资产盘点（Python）",
        "Python + Django；MySQL/PostgreSQL + Redis；资产/机房/云资源/报表", "admin",
        ["ralph"], ["资产", "盘点", "DCIM", "机房"]),
    "NetBox": ("https://github.com/netbox-community/netbox", "网络与基础设施资源台账（Python）",
        "Python + Django；PostgreSQL + Redis；IPAM/DCIM/电路/虚拟化", "admin",
        ["netbox"], ["资产", "IP", "机房", "网络", "台账"]),
    "Zabbix": ("https://github.com/zabbix/zabbix", "企业级开源监控（C/PHP）",
        "C 服务端 + PHP 前端；MySQL/PostgreSQL；Agent/SNMP/模板/告警", "dashboard",
        ["zabbix"], ["监控", "告警", "设备", "巡检"]),
    "LibreNMS": ("https://github.com/librenms/librenms", "开源网络设备监控（PHP）",
        "PHP + Laravel；MySQL/MariaDB + RRD；SNMP 自动发现 + 告警", "dashboard",
        ["librenms"], ["监控", "网络", "设备"]),
    "OCS Inventory": ("https://github.com/OCSInventory-NG/OCSInventory-ocsreports", "开源软硬件资产盘点",
        "Agent（多平台）+ PHP 报表端；MySQL；自动采集软硬件清单", "admin",
        ["ocsinventory", "ocs"], ["资产", "盘点", "软件清单"]),
    "Sentry": ("https://github.com/getsentry/sentry", "开源错误监控/应用性能（Python）",
        "Python + Django + React；PostgreSQL + Kafka + Snuba；异常聚合/告警/性能追踪", "dashboard",
        ["sentry"], ["错误监控", "日志", "告警"]),
    "Grafana": ("https://github.com/grafana/grafana", "开源可观测性看板（Go+React）",
        "Go 后端 + React 前端；接 Prometheus/Loki/各类 SQL；告警/面板变量", "dashboard",
        ["grafana"], ["监控", "看板", "大屏", "时序"]),
    "Rundeck": ("https://github.com/rundeck/rundeck", "开源运维作业调度（Java）",
        "Java + Grails + Vue；H2/MySQL/PostgreSQL；脚本编排/定时/审批/审计", "admin",
        ["rundeck"], ["运维", "作业", "调度", "脚本"]),
}

# ---- BI/报表/大屏 ---------------------------------------------------------------------------
_BI = {
    "DataEase": ("https://github.com/dataease/dataease", "国产开源 BI 数据可视化（Java）",
        "Java + Spring Boot + Vue；MySQL/Doris 引擎；拖拽仪表板 + 数据大屏", "dashboard",
        ["dataease"], ["BI", "报表", "看板", "大屏", "国产"]),
    "JimuReport": ("https://github.com/jeecgboot/JimuReport", "积木报表/大屏设计器（Java）",
        "Java + Spring Boot + Vue3；MySQL 等数据源；在线设计报表/大屏/打印模板", "dashboard",
        ["jimureport", "积木报表"], ["报表", "打印", "大屏", "设计器"]),
    "AJ-Report": ("https://github.com/anji-plus/report", "开源大屏设计器（Java）",
        "Java + Spring Boot + Vue；MySQL 存储 + 多数据源；拖拽大屏", "dashboard",
        ["aj-report"], ["大屏", "设计器", "可视化"]),
    "GoView": ("https://github.com/dromara/go-view", "开源大屏低代码平台（Vue3）",
        "Vue3 + TypeScript + Naive UI + ECharts；纯前端可配后端；拖拽大屏", "dashboard",
        ["goview", "go-view"], ["大屏", "低代码", "图表"]),
}

# ---- 工作流/调度 ------------------------------------------------------------------------------
_WORKFLOW = {
    "Activiti": ("https://github.com/Activiti/Activiti", "开源 BPMN 工作流引擎（Java）",
        "Java + Spring Boot 集成；MySQL/PostgreSQL；BPMN 2.0 建模与审批", "admin",
        ["activiti"], ["工作流", "审批", "BPMN", "流程"]),
    "Camunda": ("https://github.com/camunda/camunda-bpm-platform", "开源 BPMN/DMN 平台（Java）",
        "Java + Spring Boot；MySQL/PostgreSQL；BPMN + DMN 决策表 + 任务台", "admin",
        ["camunda"], ["工作流", "审批", "BPMN", "决策"]),
    "Apache Airflow": ("https://github.com/apache/airflow", "开源数据任务编排（Python）",
        "Python + Celery；PostgreSQL/MySQL + Redis；DAG 调度/重试/监控", "admin",
        ["airflow"], ["数据同步", "ETL", "调度", "任务编排"]),
}

# ---- IoT/车队/能源/农业 ------------------------------------------------------------------------
_IOT = {
    "ThingsBoard": ("https://github.com/thingsboard/thingsboard", "开源 IoT 平台（Java）",
        "Java + Spring + Angular；PostgreSQL/Cassandra + Kafka 可选；设备接入/规则链/看板", "dashboard",
        ["thingsboard"], ["物联网", "设备", "传感器", "能耗", "采集"]),
    "Node-RED": ("https://github.com/node-red/node-red", "流式可视化编排（Node）",
        "Node.js + 浏览器流编辑器；MQTT/HTTP/串口节点；硬件/协议集成", "admin",
        ["node-red", "nodered"], ["物联网", "硬件", "网关", "编排"]),
    "Home Assistant": ("https://github.com/home-assistant/core", "开源智能家居/楼宇自动化（Python）",
        "Python + SQLite/MariaDB/PostgreSQL；设备集成 2000+；自动化/面板", "dashboard",
        ["homeassistant", "home assistant"], ["智能楼宇", "宿舍", "能耗", "门禁", "家居"]),
    "openEMS": ("https://github.com/OpenEMS/openems", "开源能源管理系统（Java）",
        "Java OSGi + Angular UI；InfluxDB 时序；光伏/储能/充电桩控制", "dashboard",
        ["openems"], ["能源", "能耗", "光伏", "充电桩"]),
    "farmOS": ("https://github.com/farmOS/farmOS", "开源农场管理（Drupal/PHP）",
        "PHP + Drupal；PostgreSQL + PostGIS；地块/种植/养殖/投入品记录", "admin",
        ["farmos"], ["农场", "农业", "种植", "养殖"]),
    "Traccar": ("https://github.com/traccar/traccar", "开源 GPS 定位跟踪（Java）",
        "Java + Jetty + React 前端；MySQL/PostgreSQL/H2；200+ GPS 协议/围栏/报表", "dashboard",
        ["traccar"], ["车辆", "GPS", "定位", "轨迹", "车队"]),
    "Fleetbase": ("https://github.com/fleetbase/fleetbase", "开源物流/车队操作系统（PHP+Node）",
        "PHP + Laravel API + Ember 前端 + Node 实时；MySQL + Redis + OSRM 路线", "admin",
        ["fleetbase"], ["物流", "车队", "配送", "运输"]),
}

# ---- 视频/直播/媒体 ------------------------------------------------------------------------------
_MEDIA = {
    "MediaCMS": ("https://github.com/mediacms-io/mediacms", "开源视频媒体平台（Python）",
        "Python + Django + React；PostgreSQL + Redis + Celery；转码/分类/评论/嵌入", "portal",
        ["mediacms"], ["视频", "媒体库", "转码", "课程视频"]),
    "PeerTube": ("https://github.com/Chocobozzz/PeerTube", "开源去中心化视频平台（Node）",
        "Node.js + Angular；PostgreSQL + Redis；P2P 播放/频道/直播", "portal",
        ["peertube"], ["视频", "频道", "直播"]),
    "Ant Media Server": ("https://github.com/ant-media/Ant-Media-Server", "开源低延迟流媒体（Java）",
        "Java + WebRTC/HLS/RTMP；自适应码率；REST 管理与集群", "admin",
        ["ant media"], ["直播", "流媒体", "webRTC", "转播"]),
    "Owncast": ("https://github.com/owncast/owncast", "开源自托管直播平台（Go）",
        "Go 单二进制 + React 管理；RTMP 推流 + HLS 播放 + 聊天", "admin",
        ["owncast"], ["直播", "推流", "活动直播"]),
    "SRS": ("https://github.com/ossrs/srs", "国产开源实时音视频服务器（C++）",
        "C++ 单进程；RTMP/HLS/WebRTC/SRT；集群与回调 API", "admin",
        ["srs"], ["直播", "流媒体", "国产", "音视频"]),
}

# ---- 表单/问卷/投票/参与式治理 ----------------------------------------------------------------------
_FORMS = {
    "LimeSurvey": ("https://github.com/LimeSurvey/LimeSurvey", "老牌开源问卷调查（PHP）",
        "PHP + MySQL/PostgreSQL；题型丰富/逻辑跳转/配额/导出 SPSS", "form",
        ["limesurvey"], ["问卷", "调查", "测评", "投票", "满意度"]),
    "OhMyForm": ("https://github.com/ohmyform/ohmyform", "开源表单收集（Typeform 替代）",
        "Node.js + NestJS + React；MongoDB；拖拽建表/嵌入/通知", "form",
        ["ohmyform"], ["表单", "问卷", "收集", "报名"]),
    "Decidim": ("https://github.com/decidim/decidim", "参与式民主平台（Ruby，市政/校园共治）",
        "Ruby on Rails + GraphQL + React；PostgreSQL + Redis；提案/投票/预算/会议", "portal",
        ["decidim"], ["提案", "投票", "民主", "共治", "公示", "意见征集"]),
    "Consul": ("https://github.com/consuldemocracy/consuldemocracy", "公民参与/市政投票平台（Ruby）",
        "Ruby on Rails；PostgreSQL + Redis；提案/辩论/预算投票/立法批注", "portal",
        ["consul"], ["提案", "投票", "意见", "预算参与"]),
}

# ---- 电子签/合同 -------------------------------------------------------------------------------------
_ESIGN = {
    "OpenSign": ("https://github.com/OpenSignLabs/OpenSign", "开源自托管电子签（Node/React）",
        "Node.js + Express + React；MongoDB；PDF 签署流/多方签署/审计轨迹", "admin",
        ["opensign"], ["电子签", "签署", "合同", "签名"]),
    "DocuSeal": ("https://github.com/docusealco/docuseal", "开源电子签（Ruby，体验佳）",
        "Ruby on Rails + Vue；PostgreSQL/SQLite；模板/签署请求/提醒/审计", "admin",
        ["docuseal"], ["电子签", "签署", "合同"]),
}

# ---- 统一认证 -----------------------------------------------------------------------------------------
_SSO = {
    "Keycloak": ("https://github.com/keycloak/keycloak", "开源身份认证与 SSO（Java）",
        "Java + Quarkus；MySQL/PostgreSQL；OIDC/SAML/LDAP 联邦 + 主题定制", "admin",
        ["keycloak"], ["SSO", "统一认证", "单点登录", "身份"]),
    "authentik": ("https://github.com/goauthentik/authentik", "开源身份提供商（Python/Go）",
        "Python + Django + Go 代理 + React；PostgreSQL + Redis；OIDC/SAML/LDAP/流程化策略", "admin",
        ["authentik"], ["SSO", "统一认证", "身份"]),
    "Casdoor": ("https://github.com/casdoor/casdoor", "国产开源 UI 优先 SSO（Go）",
        "Go + React；MySQL/PostgreSQL；OIDC/SAML/CAS + 多应用管理", "admin",
        ["casdoor"], ["SSO", "统一认证", "国产"]),
}

# ---- 消息/触达 -----------------------------------------------------------------------------------------
_MSG = {
    "listmonk": ("https://github.com/knadh/listmonk", "开源邮件/短信群发（Go）",
        "Go + React；PostgreSQL；名单/模板/活动/统计", "admin",
        ["listmonk"], ["邮件", "群发", "通知", "短信"]),
    "Novu": ("https://github.com/novuhq/novu", "开源通知基础设施（Node）",
        "Node.js + NestJS + React；MongoDB + Redis；邮件/短信/推送/站内信统一编排", "admin",
        ["novu"], ["通知", "消息", "推送", "站内信"]),
}

# ---- 物业/设施/空间 --------------------------------------------------------------------------------------
_PROPERTY = {
    "CMDBuild": ("https://github.com/tecnoteca/cmdbuild", "开源 CMDB/资产设施数据管理（Java）",
        "Java + Tomcat + ExtJS；PostgreSQL/PostGIS；可建模的数据/流程/GIS/BIM", "admin",
        ["cmdbuild"], ["设施", "资产", "空间", "建模"]),
    "openMAINT": ("https://github.com/tecnoteca/openmaint", "开源物业设施维护管理（Java，基于 CMDBuild）",
        "Java + Tomcat + ExtJS；PostgreSQL/PostGIS；楼宇/维护工单/巡检/空间", "admin",
        ["openmaint"], ["物业", "设施", "楼宇", "维护", "巡检"]),
    "PropertyWebBuilder": ("https://github.com/etewiah/property_web_builder", "开源房产/公寓网站（Ruby）",
        "Ruby on Rails + Vue；PostgreSQL；房源/多语言/SEO", "portal",
        ["propertywebbuilder"], ["房产", "房源", "公寓", "租售"]),
}

# ---- OA/政务 ---------------------------------------------------------------------------------------------
_OA = {
    "o2oa": ("https://github.com/o2oa/o2oa", "国产开源 OA 协同办公（Java）",
        "Java + H2/MySQL/Oracle 等；流程/门户/内容/会议/日程/移动办公", "admin",
        ["o2oa", "o2"], ["OA", "公文", "公告", "协同办公", "门户"]),
}

# ---- 项目管理 ----------------------------------------------------------------------------------------------
_PM = {
    "Taiga": ("https://github.com/taigaio/taiga", "开源敏捷项目管理（Python）",
        "Python + Django + Angular；PostgreSQL + RabbitMQ；Scrum/看板/史诗/wiki", "admin",
        ["taiga"], ["项目", "敏捷", "看板", "任务"]),
    "Redmine": ("https://github.com/redmine/redmine", "经典项目管理与缺陷跟踪（Ruby）",
        "Ruby on Rails；MySQL/PostgreSQL；多项目/甘特/工时/插件生态", "admin",
        ["redmine"], ["项目", "缺陷", "工单", "跟踪"]),
    "OpenProject": ("https://github.com/opf/openproject", "企业项目管理（Ruby）",
        "Ruby on Rails + Angular；PostgreSQL；计划/甘特/成本/会议纪要/BIM 可选", "admin",
        ["openproject"], ["项目", "甘特", "计划", "会议"]),
    "Kanboard": ("https://github.com/kanboard/kanboard", "极简看板（PHP）",
        "PHP + SQLite/MySQL/PostgreSQL；看板/泳道/自动化动作", "admin",
        ["kanboard"], ["看板", "任务", "轻量"]),
    "Leantime": ("https://github.com/Leantime/leantime", "面向非 PM 的项目管理（PHP）",
        "PHP + MySQL/MariaDB；目标/里程碑/看板/创意板/工时", "admin",
        ["leantime"], ["项目", "里程碑", "目标"]),
    "Focalboard": ("https://github.com/mattermost/focalboard", "开源看板/表格项目管理（Go）",
        "Go 服务端 + React；SQLite/PostgreSQL/MySQL；看板/表格/画廊视图", "admin",
        ["focalboard"], ["看板", "项目", "notion 替代"]),
    "Wekan": ("https://github.com/wekan/wekan", "开源看板（JS/Meteor）",
        "Node.js + Meteor + Blaze；MongoDB；看板/泳道/规则自动化", "admin",
        ["wekan"], ["看板", "任务"]),
}

# ---- 电商（Node/Python/Java）--------------------------------------------------------------------------------
_ECOM2 = {
    "Vendure": ("https://github.com/vendure-ecommerce/vendure", "无头电商框架（Node/TS）",
        "TypeScript + NestJS + GraphQL；PostgreSQL/MySQL；Angular 管理端", "admin",
        ["vendure"], ["电商", "无头", "商城"]),
    "Medusa": ("https://github.com/medusajs/medusa", "开源电商引擎（Node）",
        "Node.js + TypeScript + React 管理端；PostgreSQL + Redis；模块化商务", "admin",
        ["medusa"], ["电商", "商城", "无头"]),
    "Saleor": ("https://github.com/saleor/saleor", "GraphQL 电商引擎（Python）",
        "Python + Django + GraphQL + React 管理端；PostgreSQL + Redis", "admin",
        ["saleor"], ["电商", "商城", "graphql"]),
    "Shopizer": ("https://github.com/shopizer-ecommerce/shopizer", "Java 开源商城",
        "Java + Spring Boot + Angular 前端；MySQL + Elasticsearch；多店/多语言", "admin",
        ["shopizer"], ["商城", "电商", "java"]),
}

# ---- 酒店/餐饮/POS -------------------------------------------------------------------------------------------
_HOSP = {
    "QloApps": ("https://github.com/Qloapps/QloApps", "开源酒店预订与客房管理（PHP）",
        "PHP + Symfony 组件（PrestaShop 衍生）；MySQL；房型/库存/预订/前台", "booking",
        ["qloapps", "qlo"], ["酒店", "民宿", "客房", "预订", "宾馆"]),
    "TastyIgniter": ("https://github.com/tastyigniter/TastyIgniter", "开源餐饮点餐系统（PHP）",
        "PHP + Laravel；MySQL；堂食/外卖/桌台/菜单/订单", "admin",
        ["tastyigniter"], ["餐饮", "点餐", "外卖", "食堂", "桌台"]),
    "OSPOS": ("https://github.com/opensourcepos/opensourcepos", "开源收银 POS（PHP）",
        "PHP + CodeIgniter + Bootstrap；MySQL；销售/库存/客户/报表/条码", "admin",
        ["ospos", "open source pos"], ["收银", "POS", "门店", "零售", "超市"]),
}

# ---- 存证/溯源 --------------------------------------------------------------------------------------------------
_CHAIN = {
    "FISCO BCOS": ("https://github.com/FISCO-BCOS/FISCO-BCOS", "国产开源区块链底层平台（微众银行）",
        "C++ 核心 + Java SDK；国密支持；联盟链存证/溯源/合约", "admin",
        ["fisco", "bcos"], ["存证", "溯源", "区块链", "防伪"]),
}

EXTRA_OSS = {}
for _group in (_JAVA, _GO_NET, _PHP, _PORTAL, _KNOWLEDGE, _COMMUNITY, _HELPDESK,
               _BOOKING, _LMS, _MEDICAL, _LIBRARY, _MEMBERSHIP, _HR, _CRM,
               _FINANCE, _OPS, _BI, _WORKFLOW, _IOT, _MEDIA, _FORMS, _ESIGN,
               _SSO, _MSG, _PROPERTY, _OA, _PM, _ECOM2, _HOSP, _CHAIN):
    for _name, (_url, _role, _stack, _arch, _aliases, _kws) in _group.items():
        EXTRA_OSS[_name] = dict(url=_url, role=_role, stack=_stack, arch=_arch,
                                aliases=_aliases, kws=_kws)

# keywords for projects already defined in build.py (used by assignment scoring)
KWS_EXISTING = {
    "RuoYi": ["后台", "权限", "快速开发"],
    "JeecgBoot": ["低代码", "表单", "报表", "代码生成"],
    "Yudao": ["后台", "商城", "权限"],
    "Vben Admin": ["前端", "管理台"],
    "NocoBase": ["低代码", "无代码", "数据建模", "台账"],
    "Directus": ["无头", "数据管理", "内容管理", "素材"],
    "Baserow": ["多维表格", "表格", "协作"],
    "Teable": ["多维表格", "协同", "表格"],
    "Next.js": ["官网", "门户", "SEO", "落地页"],
    "Supabase": ["实时", "认证", "小程序"],
    "Appsmith": ["低代码", "内部工具", "拖拽"],
    "ToolJet": ["低代码", "内部工具"],
    "Budibase": ["低代码", "内部工具"],
    "Strapi": ["内容管理", "无头", "门户", "栏目", "素材"],
    "Payload CMS": ["无头", "内容"],
    "Wiki.js": ["知识库", "wiki", "文档"],
    "Outline": ["知识库", "文档", "团队文档"],
    "AppFlowy": ["笔记", "知识", "notion"],
    "Discourse": ["论坛", "社区", "讨论"],
    "Formbricks": ["问卷", "调研", "满意度", "反馈"],
    "Flowable": ["工作流", "审批", "BPMN", "流程引擎"],
    "n8n": ["自动化", "通知", "同步", "集成"],
    "Dify": ["AI", "智能", "大模型", "问答", "审核"],
    "Moodle": ["课程", "考试", "培训", "学习", "教学"],
    "Odoo": ["ERP", "进销存", "财务", "制造"],
    "ERPNext": ["ERP", "进销存", "生产", "财务"],
    "Snipe-IT": ["资产", "领用", "归还", "条码", "设备", "耗材"],
    "Cal.com": ["预约", "日程", "排期", "档期"],
    "Metabase": ["看板", "BI", "报表", "数据分析", "统计"],
    "Apache Superset": ["BI", "可视化", "数据", "报表"],
    "Apache ECharts": ["大屏", "图表", "可视化"],
    "GLPI": ["ITSM", "工单", "资产", "运维", "报修"],
    "Documenso": ["电子签", "签署", "签名", "合同"],
    "Plane": ["项目", "任务", "迭代", "issue"],
    "OpenClinica": ["临床", "EDC", "试验", "研究"],
}

# arch -> ordered fallback pool (each project still capped by assign logic)
FALLBACK_POOLS = {
    "admin": ["RuoYi", "JeecgBoot", "Yudao", "Guns", "JeeSite", "pig", "lamp-cloud",
              "go-admin", "Gin-Vue-Admin", "RuoYi-Cloud", "ABP Framework", "eladmin",
              "RuoYi-Vue-Plus", "Appsmith", "ToolJet", "Budibase", "Directus", "NocoBase"],
    "portal": ["Halo", "WordPress", "Typecho", "Ghost", "Grav", "Joomla", "Drupal",
               "Astro", "Next.js", "Strapi"],
    "booking": ["Easy!Appointments", "MRBS", "Cal.com", "Indico"],
    "form": ["LimeSurvey", "Formbricks", "OhMyForm", "TCExam", "Moodle"],
    "dashboard": ["DataEase", "Metabase", "JimuReport", "AJ-Report", "GoView",
                  "Grafana", "Apache Superset"],
    "knowledge": ["BookStack", "Wiki.js", "Outline", "DokuWiki", "MediaWiki", "MrDoc", "Docsify"],
    "mobile": ["Gin-Vue-Admin", "go-admin", "RuoYi", "JeecgBoot", "Yudao", "Appsmith"],
}
