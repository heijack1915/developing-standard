import streamlit as st

DEFAULTS = {
    "current_step": 0,
    # 项目信息
    "project_name": "",
    "project_desc": "",
    "team_members": [],  # [{name, role}]
    # 技术栈
    "languages": [],
    "frontend_framework": "",
    "backend_framework": "",
    "database": [],
    "infra": [],
    # 架构
    "arch_pattern": "",
    "comm_style": "",
    "data_strategy": "",
    # 接口契约
    "api_spec_format": "",
    "api_versioning": "",
    "api_auto_doc": True,
    # 模块划分
    "modules": [],  # [{name, desc, owner, provides: [], needs: []}]
    "module_connections": [],  # [{from, to, what, direction}]
    # 代码规范
    "dir_structure": "",
    "naming_style": "",
    "git_branch_strategy": "",
    "commit_format": "",
    "linter": "",
    "git_platform": "",
    "git_platform_type": "",
    "git_platform_url": "",
    "mr_name": "Merge Request",
    # 可观测性
    "log_format": "",
    "log_levels": [],
    "metrics_tool": "",
    "tracing_tool": "",
    "alert_channel": "",
    # CI/CD
    "ci_stages": [],
    "quality_gates": [],
    "deploy_strategy": "",
    # 安全
    "auth_method": "",
    "sensitive_handling": "",
    "security_review": "",
    # 特性开关
    "use_feature_flags": False,
    "flag_tool": "",
    # 兼容性
    "compat_level": "",
    "deprecation_period": "",
    # 文档
    "required_docs": [],
    "doc_template": "",
}


def init_state():
    for key, val in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = val


def reset_state():
    for key in DEFAULTS:
        if key in st.session_state:
            del st.session_state[key]
