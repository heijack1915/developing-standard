import streamlit as st


def render():
    st.subheader("功能开关")

    st.markdown("""
    💡 **什么是功能开关？**

    就像电灯开关——代码已经写好了，但功能可以"关着"不开放。

    **好处**：
    - 你的代码可以先合并到主分支，只要开关关着就不影响别人
    - 出问题一键关掉，不需要重新部署
    - 先给少数人试用，没问题再开放给所有人

    **如果你不确定要不要用，选"不用"就行。**
    """)

    st.session_state.use_feature_flags = st.checkbox(
        "需要使用功能开关吗？",
        value=st.session_state.use_feature_flags,
    )

    if st.session_state.use_feature_flags:
        st.info("""
        **功能开关使用规则**（自动包含在标准中）：

        1. 每个新功能通过开关控制，默认关闭
        2. 开关命名：`模块名_功能名`，如 `解析器_PDF识别`
        3. 功能稳定运行 2 周后，移除开关，代码固化
        4. 开关状态变更需通知团队
        """)
        st.session_state.flag_tool = "配置文件实现"
    else:
        st.session_state.flag_tool = "不使用"
        st.caption("不使用功能开关。代码合并时需更谨慎，建议多让同事审核。")
