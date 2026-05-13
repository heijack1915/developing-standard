import streamlit as st

AUTH_SCENARIOS = {
    "用户需要登录账号密码": "JWT Token",
    "用企业微信/钉钉等第三方账号登录": "OAuth 2.0",
    "内部服务之间互相调用，不需要用户登录": "API Key",
    "项目初期，暂时不需要登录": "暂不需要",
}

SENSITIVE_SCENARIOS = {
    "存在系统环境变量里（推荐）": "环境变量",
    "用专业的密钥管理工具": "密钥管理服务",
    "放在本地配置文件里（最简单但不安全）": "配置文件 (.env)",
}

REVIEW_SCENARIOS = {
    "每次合并代码都检查安全（最严格）": "每次合并前安全审查",
    "上线前统一检查一次": "发布前统一安全审查",
    "只检查涉及登录/支付等敏感功能的代码": "仅高危模块审查",
    "项目初期，先不管": "暂不需要",
}


def render():
    st.subheader("安全要求")

    st.markdown("""
    💡 **安全 = 防止不该看的人看到不该看的东西。**

    三个关键问题：
    1. 谁能进来？（认证）
    2. 敏感信息（密码、密钥）放哪？
    3. 什么时候做安全检查？
    """)

    # 认证
    st.markdown("#### 谁能用你的程序？")
    auth_scenario = st.radio(
        "选择认证方式",
        list(AUTH_SCENARIOS.keys()),
        key="auth_scenario",
    )
    st.session_state.auth_method = AUTH_SCENARIOS[auth_scenario]

    st.divider()

    # 敏感数据
    st.markdown("#### 密码和密钥怎么存？")
    st.caption("绝对不能写在代码里！就像你不能把银行卡密码写在纸上贴在电脑上。")
    sensitive_scenario = st.radio(
        "选择存储方式",
        list(SENSITIVE_SCENARIOS.keys()),
        key="sensitive_scenario",
    )
    st.session_state.sensitive_handling = SENSITIVE_SCENARIOS[sensitive_scenario]

    st.divider()

    # 安全审查
    st.markdown("#### 什么时候做安全检查？")
    review_scenario = st.radio(
        "选择安全审查频率",
        list(REVIEW_SCENARIOS.keys()),
        key="review_scenario",
    )
    st.session_state.security_review = REVIEW_SCENARIOS[review_scenario]

    # 自动包含
    st.divider()
    st.markdown("#### 以下规则自动包含，无需选择")
    for rule in [
        "所有用户输入必须检查合法性（防止恶意输入）",
        "密码必须加密存储",
        "日志里不能出现密码和密钥",
        "定期更新依赖包，修复已知漏洞",
    ]:
        st.checkbox(rule, value=True, disabled=True)
