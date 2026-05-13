import streamlit as st
from state import init_state
from steps import STEPS
from generator.doc_generator import generate_full_standard, generate_individual_card

st.set_page_config(
    page_title="开发标准向导",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)


def main():
    init_state()

    step = st.session_state.current_step
    total = len(STEPS)

    # ---- 顶栏进度 ----
    col_progress, col_title = st.columns([1, 4])
    with col_progress:
        st.progress((step + 1) / total)
    with col_title:
        st.title("📋 开发标准向导")

    # ---- 侧栏步骤导航 ----
    with st.sidebar:
        st.header("步骤导航")
        for i, (name, desc, _) in enumerate(STEPS):
            if i < step:
                label = f"✅ {i+1}. {name}"
            elif i == step:
                label = f"▶ **{i+1}. {name}**"
            else:
                label = f"○ {i+1}. {name}"
            if st.button(label, key=f"nav_{i}", use_container_width=True):
                st.session_state.current_step = i
                st.rerun()

        st.divider()
        if st.button("🔄 重新开始", use_container_width=True):
            for key in list(st.session_state.keys()):
                if key != "current_step":
                    del st.session_state[key]
            st.session_state.current_step = 0
            st.rerun()

    # ---- 主区域：当前步骤 ----
    step_name, step_desc, step_fn = STEPS[step]
    st.header(f"第 {step+1}/{total} 步：{step_name}")
    st.caption(step_desc)
    st.divider()
    step_fn()

    # ---- 底部导航 ----
    st.divider()
    nav_cols = st.columns([1, 1, 1, 1])
    with nav_cols[0]:
        if step > 0:
            if st.button("⬅ 上一步", use_container_width=True):
                st.session_state.current_step = step - 1
                st.rerun()

    with nav_cols[1]:
        if step < total - 1:
            if st.button("下一步 ➡", use_container_width=True, type="primary"):
                st.session_state.current_step = step + 1
                st.rerun()

    with nav_cols[2]:
        if st.button("📄 预览标准", use_container_width=True):
            _show_preview()

    with nav_cols[3]:
        if st.button("💾 导出 Markdown", use_container_width=True):
            _export_markdown()


def _show_preview():
    doc = generate_full_standard(st.session_state)
    st.markdown("---")
    st.markdown("## 📄 开发标准预览")
    st.markdown(doc)
    st.markdown("---")

    # 个人分工卡预览
    members = st.session_state.get("team_members", [])
    if members:
        st.markdown("## 👤 个人分工卡预览")
        member_names = [m["name"] for m in members if m.get("name")]
        if member_names:
            selected = st.selectbox("选择成员", member_names, key="preview_member")
            card = generate_individual_card(st.session_state, selected)
            st.markdown(card)


def _export_markdown():
    doc = generate_full_standard(st.session_state)
    project = st.session_state.get("project_name", "开发标准")

    # 完整标准
    st.download_button(
        label="下载完整开发标准 (.md)",
        data=doc,
        file_name=f"{project}_开发标准.md",
        mime="text/markdown",
    )

    # 个人分工卡
    members = st.session_state.get("team_members", [])
    for member in members:
        name = member.get("name", "")
        if not name:
            continue
        card = generate_individual_card(st.session_state, name)
        st.download_button(
            label=f"下载 {name} 的分工卡 (.md)",
            data=card,
            file_name=f"{project}_{name}_分工卡.md",
            mime="text/markdown",
        )


if __name__ == "__main__":
    main()
