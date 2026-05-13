import streamlit as st

COMPAT_SCENARIOS = {
    "接口改了必须保留老版本，给使用方时间迁移（推荐）": "严格兼容",
    "新代码能读老数据就行": "向前兼容",
    "我们人少，改了就改了": "不保证兼容",
}

DEPRECATION_SCENARIOS = {
    "6 个月（行业推荐，给足时间）": "6 个月",
    "3 个月（较快节奏）": "3 个月",
    "1 个月（紧凑）": "1 个月",
}


def render():
    st.subheader("兼容与变更")

    st.markdown("""
    💡 **为什么需要兼容性规则？**

    你改了水管口径，已经接上的管子怎么办？
    - 提前通知 → 给对方时间改 → 老口径保留一段时间 → 确认都改完了再拆

    程序的接口也一样：改了接口，使用这个接口的模块需要时间适应。
    兼容性规则就是约定这个"适应期"有多长。
    """)

    # 兼容级别
    st.markdown("#### 接口改了之后，老版本保留多久？")
    compat_scenario = st.radio(
        "选择兼容策略",
        list(COMPAT_SCENARIOS.keys()),
        key="compat_scenario",
    )
    st.session_state.compat_level = COMPAT_SCENARIOS[compat_scenario]

    st.divider()

    # 废弃周期
    st.markdown("#### 一个接口决定废弃后，保留多久？")
    deprec_scenario = st.radio(
        "选择废弃过渡期",
        list(DEPRECATION_SCENARIOS.keys()),
        key="deprec_scenario",
    )
    st.session_state.deprecation_period = DEPRECATION_SCENARIOS[deprec_scenario]

    # 自动包含
    st.divider()
    st.markdown("#### 以下规则自动包含")
    for rule in [
        "新增字段必须有默认值，不影响老代码",
        "删除字段前必须先通知所有使用方",
        "接口变更必须更新版本号",
    ]:
        st.checkbox(rule, value=True, disabled=True)
