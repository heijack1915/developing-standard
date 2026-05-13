import streamlit as st

LOG_SCENARIOS = {
    "每条日志像填表一样整齐（推荐）": "结构化 JSON 日志",
    "随便写，人能看懂就行": "纯文本日志",
}

METRICS_SCENARIOS = {
    "需要专业监控仪表盘": "Prometheus + Grafana",
    "用阿里云的监控": "阿里云 ARMS",
    "用 AWS 的监控": "CloudWatch (AWS)",
    "项目初期，先不管": "暂不需要",
}

TRACING_SCENARIOS = {
    "需要追踪一个请求经过了哪些模块": "OpenTelemetry",
    "项目初期，先不管": "暂不需要",
}

ALERT_SCENARIOS = {
    "发到工作群（企业微信/钉钉）": "企业微信/钉钉",
    "发邮件": "邮件",
    "发到 Slack": "Slack",
    "项目初期，先不管": "暂不需要",
}


def render():
    st.subheader("运行监控")

    st.markdown("""
    💡 **程序上线后出了问题，你怎么知道？**

    就像开车——仪表盘告诉你速度、油量、发动机状态。
    程序也需要"仪表盘"：
    - **日志** = 行车记录仪（记录每一步做了什么）
    - **监控** = 仪表盘（关键数字实时显示）
    - **追踪** = 导航轨迹（一个请求经过了哪些模块）
    - **告警** = 故障灯亮了（出问题自动通知你）

    项目初期可以先不管，后面再加。
    """)

    # 日志
    st.markdown("#### 日志格式")
    log_scenario = st.radio(
        "日志怎么记？",
        list(LOG_SCENARIOS.keys()),
        key="log_scenario",
    )
    st.session_state.log_format = LOG_SCENARIOS[log_scenario]

    st.caption("日志级别（从详细到严重）：")
    selected_levels = []
    for level, desc in [
        ("DEBUG", "调试信息，开发时看"),
        ("INFO", "正常运行记录"),
        ("WARN", "可能有问题"),
        ("ERROR", "出错了"),
        ("FATAL", "严重错误，可能崩了"),
    ]:
        default = level in st.session_state.log_levels if st.session_state.log_levels else level != "DEBUG"
        if st.checkbox(f"**{level}** — {desc}", value=default, key=f"log_level_{level}"):
            selected_levels.append(level)
    st.session_state.log_levels = selected_levels

    st.divider()

    # 监控
    st.markdown("#### 监控指标")
    metrics_scenario = st.radio(
        "需要监控仪表盘吗？",
        list(METRICS_SCENARIOS.keys()),
        key="metrics_scenario",
    )
    st.session_state.metrics_tool = METRICS_SCENARIOS[metrics_scenario]

    st.divider()

    # 追踪
    st.markdown("#### 请求追踪")
    tracing_scenario = st.radio(
        "需要追踪请求链路吗？",
        list(TRACING_SCENARIOS.keys()),
        key="tracing_scenario",
    )
    st.session_state.tracing_tool = TRACING_SCENARIOS[tracing_scenario]

    st.divider()

    # 告警
    st.markdown("#### 出了问题通知谁？")
    alert_scenario = st.radio(
        "告警发到哪里？",
        list(ALERT_SCENARIOS.keys()),
        key="alert_scenario",
    )
    st.session_state.alert_channel = ALERT_SCENARIOS[alert_scenario]
