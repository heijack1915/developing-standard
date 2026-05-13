import streamlit as st

CI_STAGE_DESCS = {
    "自动检查代码格式": "提交代码时自动检查格式对不对",
    "自动跑测试": "提交代码时自动跑测试，确保没改坏东西",
    "自动打包": "测试通过后自动打包程序",
    "安全扫描": "自动检查有没有已知安全漏洞",
}

GATE_DESCS = {
    "测试必须全部通过": "有测试失败就不让合并",
    "代码格式必须规范": "格式不对就不让合并",
    "至少 1 人审核通过": "别人看过了觉得没问题才能合并",
}

DEPLOY_SCENARIOS = {
    "手动点按钮才部署（最安全）": "手动部署",
    "测试通过后自动部署（最快）": "自动部署 (CD)",
    "先部署给少量用户试试，没问题再全量": "灰度发布",
}


def render():
    st.subheader("自动检查与部署")

    st.markdown("""
    💡 **什么是 CI/CD？**

    简单说就是：**每次提交代码，系统自动帮你检查和部署。**

    - 没有 CI/CD → 代码合并后手动测试 → 经常出问题才发现
    - 有 CI/CD → 每次提交自动检查 → 有问题立刻发现，不会拖到最后

    就像交作业前的自动检查器——格式不对打回去重写，全过了才能交。
    """)

    # CI 阶段
    st.markdown("#### 提交代码时自动做什么检查？")
    st.caption('建议至少开启"自动跑测试"。')
    selected_stages = []
    for stage, desc in CI_STAGE_DESCS.items():
        if st.checkbox(f"**{stage}** — {desc}",
                       value=stage in st.session_state.ci_stages,
                       key=f"ci_{stage}"):
            selected_stages.append(stage)
    st.session_state.ci_stages = selected_stages

    st.divider()

    # 质量门禁
    st.markdown("#### 什么情况下不允许合并代码？")
    st.caption("这些条件不满足，代码就不能合并到正式版。")
    selected_gates = []
    for gate, desc in GATE_DESCS.items():
        if st.checkbox(f"**{gate}** — {desc}",
                       value=gate in st.session_state.quality_gates,
                       key=f"gate_{gate}"):
            selected_gates.append(gate)
    st.session_state.quality_gates = selected_gates

    st.divider()

    # 部署
    st.markdown("#### 测试通过后怎么上线？")
    deploy_scenario = st.radio(
        "选择部署方式",
        list(DEPLOY_SCENARIOS.keys()),
        key="deploy_scenario",
    )
    st.session_state.deploy_strategy = DEPLOY_SCENARIOS[deploy_scenario]
