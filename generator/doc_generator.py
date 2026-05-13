"""Generate the final development standard document from wizard inputs."""

import streamlit as st
from datetime import datetime


def _s(obj, default="未设置"):
    if obj is None:
        return default
    if isinstance(obj, str) and not obj.strip():
        return default
    if isinstance(obj, list) and not obj:
        return default
    return obj


def _list_items(items):
    if not items:
        return "（未设置）"
    return "\n".join(f"- {item}" for item in items)


def _module_table(modules):
    if not modules:
        return "（未定义模块）"
    lines = []
    for i, m in enumerate(modules, 1):
        name = m.get("name", "未命名")
        owner = m.get("owner", "未分配")
        desc = m.get("desc", "无描述")
        provides = m.get("provides", [])
        needs = m.get("needs", [])
        lines.append(f"**模块 {i}：{name}**")
        lines.append(f"- 负责人：{owner}")
        lines.append(f"- 职责：{desc}")
        if provides:
            lines.append("- 提供的接口：")
            for p in provides:
                if p.get("name"):
                    lines.append(f"  - `{p['name']}`: {p.get('desc', '')}")
        if needs:
            lines.append("- 依赖的外部接口：")
            for n in needs:
                if n.get("name"):
                    lines.append(f"  - 来自 **{n['name']}**：{n.get('desc', '')}")
        lines.append("")
    return "\n".join(lines)


def _individual_assignment(modules, member_name):
    my_modules = [m for m in modules if m.get("owner") == member_name]
    if not my_modules:
        return "暂无分配模块。"

    lines = []
    for m in my_modules:
        name = m.get("name", "未命名")
        desc = m.get("desc", "无描述")
        provides = m.get("provides", [])
        needs = m.get("needs", [])

        lines.append(f"#### 你负责的模块：{name}")
        lines.append(f"- 职责：{desc}")
        lines.append("")

        if provides:
            lines.append("**你必须实现的接口（其他人会调用这些）：**")
            for p in provides:
                if p.get("name"):
                    lines.append(f"- `{p['name']}`: {p.get('desc', '')}")
            lines.append("")
            lines.append("> ⚠️ 这些接口的格式必须严格按照接口契约定义，不得自行修改。")
            lines.append("")

        if needs:
            lines.append("**你依赖的外部接口（其他人会提供给你）：**")
            for n in needs:
                if n.get("name"):
                    lines.append(f"- 来自 **{n['name']}**：{n.get('desc', '')}")
            lines.append("")
            lines.append("> 你只需要按接口调用，不需要关心对方的实现细节。")
            lines.append("")

    return "\n".join(lines)


def _git_section(state):
    """Generate Git platform specific section."""
    platform = state.get("git_platform", "")
    platform_type = state.get("git_platform_type", "")
    platform_url = state.get("git_platform_url", "")
    mr_name = state.get("mr_name", "Merge Request")
    branch = state.get("git_branch_strategy", "GitHub Flow")

    lines = [
        f"### 6.3 代码托管平台",
        f"- **平台**：{_s(platform)}",
    ]

    if platform_url:
        lines.append(f"- **地址**：`{platform_url}`")

    # 长亭 GitLab 专属配置
    if "长亭" in platform or "chaitin" in platform.lower():
        lines.append(f"""
### 6.4 长亭 GitLab 专属规范

- **仓库地址**：`git.in.chaitin.net`
- **合并方式**：{mr_name}（MR）
- **分支命名规范**：
  - 新功能：`feat/功能描述`（如 `feat/user-login`）
  - 修Bug：`fix/问题描述`（如 `fix/login-error`）
  - 优化：`improve/优化描述`（如 `improve/api-speed`）
- **MR 流程**：
  1. 从 main 拉取最新代码
  2. 创建分支（按上述命名规范）
  3. 开发并提交代码
  4. 推送到 `git.in.chaitin.net`
  5. 创建 MR，指定审核人
  6. 至少 1 人审核通过后合并
- **禁止直接推送到 main 分支**
- **MR 描述必须包含**：改了什么、为什么改、影响范围

### 6.5 分支策略
{_s(branch)}
""")
    else:
        lines.append(f"""
### 6.4 分支策略
{_s(branch)}

### 6.5 {mr_name} 流程
1. 从主线拉取最新代码
2. 创建功能分支
3. 开发并提交代码
4. 推送到代码平台
5. 创建 {mr_name}，指定审核人
6. 审核通过后合并
""")

    return "\n".join(lines)


def generate_full_standard(state):
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    project = state.get("project_name", "未命名项目")
    mr_name = state.get("mr_name", "Merge Request")

    sections = []

    # 标题
    sections.append(f"""# {project} — 开发标准

> 本文档由 Developing Standard 向导自动生成
> 生成时间：{now}
> 所有团队成员必须遵守本文档中的规范

---""")

    # 1. 项目概述
    sections.append(f"""## 1. 项目概述

- **项目名称**：{state.get('project_name', '')}
- **项目描述**：{state.get('project_desc', '')}
- **团队成员**：

| 姓名 | 角色/专长 |
|------|-----------|
{chr(10).join(f"| {m.get('name', '')} | {m.get('role', '')} |" for m in state.get('team_members', []))}""")

    # 2. 技术栈
    sections.append(f"""## 2. 技术栈

### 编程语言
{_list_items(state.get('languages', []))}

### 前端框架
{_s(state.get('frontend_framework'))}

### 后端框架
{_s(state.get('backend_framework'))}

### 数据库
{_list_items(state.get('database', []))}

### 基础设施
{_list_items(state.get('infra', []))}""")

    # 3. 架构模式
    sections.append(f"""## 3. 架构模式

- **架构模式**：{_s(state.get('arch_pattern'))}
- **服务间通信方式**：{_s(state.get('comm_style'))}
- **数据存储策略**：{_s(state.get('data_strategy'))}""")

    # 4. 接口契约
    api_spec = state.get("api_spec_format", "OpenAPI (Swagger)")
    api_ver = state.get("api_versioning", "URL 路径版本 (/api/v1/)")
    api_auto = state.get("api_auto_doc", True)

    sections.append(f"""## 4. 接口契约 ⚠️ 核心章节

> 接口契约是团队分工后能无缝合并的根本保障。
> 所有模块间的调用必须通过本契约定义的接口，禁止绕过接口直接访问其他模块的内部实现。

### 4.1 接口规范格式
{_s(api_spec)}

### 4.2 版本管理
{_s(api_ver)}

### 4.3 文档自动生成
{"开启 — 从接口定义自动生成在线文档" if api_auto else "关闭"}

### 4.4 接口变更规则
1. 新增接口：自由添加，无需审批
2. 修改接口：必须升级版本号（如 v1 → v2），老版本保留
3. 删除接口：必须提前通知所有使用方，经过废弃周期后才可删除
4. 所有接口变更必须在 {mr_name} 中注明变更内容和影响范围""")

    # 5. 模块划分
    modules = state.get("modules", [])
    sections.append(f"""## 5. 模块划分与分工 ⚠️ 核心章节

> 每个模块是一个独立的开发单元。负责人只关注自己的模块，
> 通过接口与其他模块交互，互不干扰。

### 5.1 模块清单

{_module_table(modules)}

### 5.2 模块依赖关系图""")

    if modules:
        graph = []
        for mod in modules:
            mname = mod.get("name", "")
            for need in mod.get("needs", []):
                if need.get("name") and mname:
                    graph.append(f"- **{need['name']}** → **{mname}**：{need.get('desc', '')}")
        if graph:
            sections.append("\n".join(graph))
        else:
            sections.append("（暂无定义模块间依赖）")

    sections.append("""
### 5.3 模块开发规则
1. 每个模块的代码放在独立目录，禁止修改其他模块目录下的代码
2. 模块间只通过接口契约中定义的接口通信
3. 需要其他模块的新功能时，先提接口需求，对方实现后再调用
4. 模块内部可以自由选择实现方式，只要对外接口符合契约""")

    # 6. 代码规范
    commit_fmt = state.get("commit_format", "Conventional Commits")
    naming = state.get("naming_style", "snake_case")
    dir_struct = state.get("dir_structure", "按功能分目录（推荐）")
    linter = state.get("linter", "")

    sections.append(f"""## 6. 代码规范

### 6.1 目录结构
{_s(dir_struct)}

### 6.2 命名风格
{_s(naming)}

### 6.4 提交信息格式
{_s(commit_fmt)}

### 6.6 代码检查工具
{_s(linter) if linter else "（未设置）"}""")

    # Git 平台专属章节
    sections.append(_git_section(state))

    # 7. 可观测性
    sections.append(f"""## 7. 运行监控

### 7.1 日志
- 格式：{_s(state.get('log_format'))}
- 级别：{', '.join(state.get('log_levels', [])) or '未设置'}
- 每条日志必须包含：时间戳、级别、模块名、trace_id（如有）

### 7.2 监控指标
{_s(state.get('metrics_tool'))}

### 7.3 请求追踪
{_s(state.get('tracing_tool'))}

### 7.4 告警
{_s(state.get('alert_channel'))}""")

    # 8. CI/CD
    sections.append(f"""## 8. 自动检查与部署

### 8.1 提交代码时自动执行
{_list_items(state.get('ci_stages', []))}

### 8.2 合并代码必须满足
{_list_items(state.get('quality_gates', []))}

### 8.3 部署方式
{_s(state.get('deploy_strategy'))}""")

    # 9. 安全
    sections.append(f"""## 9. 安全要求

### 9.1 认证授权
{_s(state.get('auth_method'))}

### 9.2 敏感数据管理
{_s(state.get('sensitive_handling'))}

### 9.3 安全审查
{_s(state.get('security_review'))}

### 9.4 通用安全规则
- 所有外部输入必须校验和转义（防 SQL 注入 / XSS）
- 密码必须加密存储，不可明文
- 日志中不得记录敏感信息（密码、Token、身份证号等）
- 依赖包定期更新，修复已知漏洞
- 生产环境禁止开启 Debug 模式""")

    # 10. 特性开关
    if state.get("use_feature_flags"):
        sections.append(f"""## 10. 功能开关

- **方案**：{_s(state.get('flag_tool'))}

### 使用规则
1. 每个新功能必须通过开关控制，默认关闭
2. 开关命名：`模块名_功能名`，如 `解析器_PDF识别`
3. 功能稳定运行 2 周后，移除开关，代码固化
4. 开关状态变更需通知团队""")
    else:
        sections.append("""## 10. 功能开关

不使用功能开关。代码合并需更谨慎，建议多让同事审核。""")

    # 11. 兼容性
    sections.append(f"""## 11. 兼容与变更

### 11.1 兼容级别
{_s(state.get('compat_level'))}

### 11.2 废弃周期
{_s(state.get('deprecation_period'))}

### 11.3 兼容性规则
- 新增字段必须有默认值，不影响老调用方
- 删除字段前必须先通知所有使用方
- 接口变更必须更新版本号（如 /api/v1/ → /api/v2/）
- 变更通知至少提前一个废弃周期发出""")

    # 12. 文档
    sections.append(f"""## 12. 文档与协作

### 12.1 必须产出的文档
{_list_items(state.get('required_docs', []))}

### 12.2 文档模板
{_s(state.get('doc_template'))}

### 12.3 协作规则
- 代码合并前必须至少一人 Review 通过
- 每个模块有明确的第一负责人（代码质量兜底）
- 接口变更必须通知所有使用方，走变更审批
- 每周同步会：各模块汇报进度和接口变更计划
- 问题追踪：所有 Bug/需求 必须有 Issue 对应""")

    # 个人分工
    sections.append("""---

## 附录：个人分工卡

> 每位成员只需要关注自己的分工卡，按其中的接口要求开发，无需了解其他模块的内部实现。""")

    members = state.get("team_members", [])
    for member in members:
        name = member.get("name", "")
        if not name:
            continue
        sections.append(f"""
### {name} 的分工卡

**角色**：{member.get('role', '')}

{_individual_assignment(modules, name)}

---

**你需要遵守的规范**：
1. 代码放在自己模块的目录下，不修改其他模块的代码
2. 对外接口严格按照接口契约实现，不得自行修改格式
3. 提交代码前确保自动检查通过
4. 提交信息使用 {_s(commit_fmt)} 格式
5. 合并代码前至少一人 Review 通过
6. 接口变更必须提前通知团队

---""")

    return "\n\n".join(sections)


def generate_individual_card(state, member_name):
    modules = state.get("modules", [])
    commit_fmt = state.get("commit_format", "Conventional Commits")
    mr_name = state.get("mr_name", "Merge Request")
    platform = state.get("git_platform", "")
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    my_modules = [m for m in modules if m.get("owner") == member_name]
    member_info = next(
        (m for m in state.get("team_members", []) if m.get("name") == member_name),
        {},
    )

    lines = [
        f"# {member_name} 的开发分工卡",
        f"> 项目：{state.get('project_name', '')} | 生成时间：{now}",
        "",
        f"**角色**：{member_info.get('role', '')}",
        "",
    ]

    if not my_modules:
        lines.append("暂无分配模块。")
    else:
        for m in my_modules:
            name = m.get("name", "未命名")
            desc = m.get("desc", "无描述")
            provides = m.get("provides", [])
            needs = m.get("needs", [])

            lines.append(f"## 你负责的模块：{name}")
            lines.append(f"**职责**：{desc}")
            lines.append("")

            if provides:
                lines.append("### 你必须实现的接口")
                lines.append("> 其他模块会调用这些接口，格式必须严格按契约定义。")
                lines.append("")
                for p in provides:
                    if p.get("name"):
                        lines.append(f"- **`{p['name']}`**：{p.get('desc', '')}")
                lines.append("")

            if needs:
                lines.append("### 你依赖的外部接口")
                lines.append("> 这些接口由其他模块提供，你只需按格式调用。")
                lines.append("")
                for n in needs:
                    if n.get("name"):
                        lines.append(f"- 来自 **{n['name']}**：`{n.get('desc', '')}`")
                lines.append("")

    lines.append(f"""## 你需要遵守的规范

1. 代码放在自己模块的目录下，不修改其他模块的代码
2. 对外接口严格按照接口契约实现，不得自行修改格式
3. 提交代码前确保自动检查通过
4. 提交信息使用 {_s(commit_fmt)} 格式
5. 合并代码前至少一人 Review 通过
6. 接口变更必须提前通知团队

## 你的开发流程

1. 从代码平台拉取最新代码
2. 创建自己的分支（如 feat/xxx 或 fix/xxx）
3. 在自己模块目录下开发
4. 实现接口契约中定义的接口
5. 编写测试
6. 提交代码 → 自动检查通过
7. 创建 {mr_name}，指定审核人
8. 审核通过 → 合并""")

    if "长亭" in platform:
        lines.append("""
## 长亭 GitLab 操作

- 仓库地址：git.in.chaitin.net
- 分支命名：feat/功能名 或 fix/问题描述
- 禁止直接推送到 main
- MR 描述必须写：改了什么、为什么改、影响范围""")

    return "\n".join(lines)
