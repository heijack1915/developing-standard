import streamlit as st

DOC_DESCS = {
    "项目说明（怎么安装、怎么运行）": "README.md",
    "接口文档（每个接口怎么调用）": "接口文档",
    "架构设计（模块怎么分的、怎么交互的）": "架构设计文档",
    "变更记录（每次更新改了什么）": "CHANGELOG.md",
    "新人上手指南": "开发环境搭建指南",
    "部署文档（怎么上线）": "部署文档",
}

TEMPLATE_SCENARIOS = {
    "标准模板（详细，适合正式项目）": "标准模板（详细）",
    "精简模板（够用就行，适合小项目）": "精简模板",
}


def render():
    st.subheader("文档与协作")

    st.markdown("""
    💡 **文档 = 让别人能看懂的说明书。**

    你写的代码只有你懂 → 你请假了别人没法改 → 项目卡住。
    文档就是让别人（和未来的你）能接手的说明。

    下面列出的文档，选上就代表"必须产出，没写不能上线"。
    """)

    # 必须文档
    st.markdown("#### 必须产出的文档")
    st.caption("勾选的文档是强制性的，没写完不能发布。")
    selected_docs = []
    for desc, name in DOC_DESCS.items():
        if st.checkbox(f"**{desc}**", value=name in st.session_state.required_docs,
                       key=f"doc_{name}"):
            selected_docs.append(name)
    st.session_state.required_docs = selected_docs

    st.divider()

    # 模板
    st.markdown("#### 文档模板")
    tmpl_scenario = st.radio(
        "选择模板详细程度",
        list(TEMPLATE_SCENARIOS.keys()),
        key="tmpl_scenario",
    )
    st.session_state.doc_template = TEMPLATE_SCENARIOS[tmpl_scenario]

    # 协作规则
    st.divider()
    st.markdown("#### 协作规则（自动包含）")
    mr_name = st.session_state.get("mr_name", "Merge Request")
    for rule in [
        f"代码合并前必须至少 1 人审核通过（{mr_name}）",
        "每个模块有明确的第一负责人",
        "接口变更必须通知所有使用方",
        "每周同步会：各模块汇报进度和变更计划",
        "所有问题必须有记录（Issue），不能口头说了算",
    ]:
        st.checkbox(rule, value=True, disabled=True)
