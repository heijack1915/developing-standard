import streamlit as st


def render():
    st.subheader("项目基本信息")

    st.markdown("""
    💡 **为什么需要这些信息？**
    项目名称和描述帮助所有人理解目标，团队成员列表决定后面如何分工。
    """)

    col1, col2 = st.columns(2)
    with col1:
        st.session_state.project_name = st.text_input(
            "项目名称",
            value=st.session_state.project_name,
            placeholder="例如：标书智能辅助系统",
        )
    with col2:
        st.session_state.project_desc = st.text_area(
            "项目描述（一句话说明做什么）",
            value=st.session_state.project_desc,
            placeholder="例如：帮助销售团队自动解析招标文件并生成技术方案",
            height=68,
        )

    st.divider()
    st.markdown("#### 团队成员")
    st.caption("添加所有参与开发的人，后续步骤会将模块分配给具体的人。")

    # 已有成员列表
    for i, member in enumerate(st.session_state.team_members):
        cols = st.columns([3, 3, 1])
        with cols[0]:
            member["name"] = st.text_input(
                "姓名", value=member["name"], key=f"member_name_{i}"
            )
        with cols[1]:
            member["role"] = st.text_input(
                "角色/专长",
                value=member["role"],
                key=f"member_role_{i}",
                placeholder="例如：后端开发 / 前端开发 / 算法",
            )
        with cols[2]:
            if st.button("删除", key=f"member_del_{i}"):
                st.session_state.team_members.pop(i)
                st.rerun()

    if st.button("➕ 添加成员"):
        st.session_state.team_members.append({"name": "", "role": ""})
        st.rerun()

    # 验证提示
    if not st.session_state.project_name:
        st.warning("请填写项目名称")
    if not st.session_state.team_members:
        st.info("至少添加 1 名团队成员")
