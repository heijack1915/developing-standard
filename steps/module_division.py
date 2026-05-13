import streamlit as st


def render():
    st.subheader("模块划分与分工")

    st.markdown("""
    🎯 **这是实现"各干各的，合并无缝"的核心步骤。**

    把项目拆成独立的模块，每个模块：
    1. 有**明确的职责**（只做一件事）
    2. 有**明确的负责人**（一个人负责）
    3. 有**明确的接口**（给其他模块提供什么、需要其他模块什么）

    只要接口对得上，模块内部怎么实现都行——用不同语言也可以！
    """)

    # --- 模块列表 ---
    st.markdown("#### 定义模块")
    st.caption("把项目拆成若干个独立的部分。每个部分就是一个模块。")

    for i, mod in enumerate(st.session_state.modules):
        with st.expander(f"模块 {i+1}：{mod.get('name', '未命名')}", expanded=False):
            cols = st.columns([2, 2, 1])
            with cols[0]:
                mod["name"] = st.text_input(
                    "模块名称", value=mod.get("name", ""),
                    key=f"mod_name_{i}", placeholder="例如：文件解析模块"
                )
            with cols[1]:
                members = [m["name"] for m in st.session_state.team_members if m["name"]]
                mod["owner"] = st.selectbox(
                    "负责人",
                    options=members if members else ["(请先在步骤1添加团队成员)"],
                    index=members.index(mod.get("owner", "")) if mod.get("owner", "") in members else 0,
                    key=f"mod_owner_{i}",
                )

            mod["desc"] = st.text_area(
                "职责描述（这个模块做什么？不做什么？）",
                value=mod.get("desc", ""),
                key=f"mod_desc_{i}",
                placeholder="例如：负责解析 PDF/Word/Excel 文件，提取文本和表格。不负责AI分析。",
                height=68,
            )

            # 提供的接口
            st.markdown("**这个模块给其他模块提供什么接口？**（其他模块可以调用的功能）")
            provides = mod.get("provides", [])
            for j, prov in enumerate(provides):
                prov_cols = st.columns([3, 3, 1])
                with prov_cols[0]:
                    prov["name"] = st.text_input(
                        "接口名称", value=prov.get("name", ""),
                        key=f"mod_{i}_prov_name_{j}",
                        placeholder="例如：parse_document"
                    )
                with prov_cols[1]:
                    prov["desc"] = st.text_input(
                        "接口说明", value=prov.get("desc", ""),
                        key=f"mod_{i}_prov_desc_{j}",
                        placeholder="例如：传入文件路径，返回提取的文本"
                    )
                with prov_cols[2]:
                    if st.button("删除", key=f"mod_{i}_prov_del_{j}"):
                        provides.pop(j)
                        st.rerun()
            if st.button("➕ 添加提供的接口", key=f"mod_{i}_add_prov"):
                if "provides" not in mod:
                    mod["provides"] = []
                mod["provides"].append({"name": "", "desc": ""})
                st.rerun()
            mod["provides"] = provides

            # 依赖的接口
            st.markdown("**这个模块需要其他模块提供什么？**（这个模块调用的外部功能）")
            needs = mod.get("needs", [])
            for j, need in enumerate(needs):
                need_cols = st.columns([3, 3, 1])
                with need_cols[0]:
                    need["name"] = st.text_input(
                        "依赖的模块", value=need.get("name", ""),
                        key=f"mod_{i}_need_name_{j}",
                        placeholder="例如：AI分析模块"
                    )
                with need_cols[1]:
                    need["desc"] = st.text_input(
                        "需要什么接口", value=need.get("desc", ""),
                        key=f"mod_{i}_need_desc_{j}",
                        placeholder="例如：analyze_text(text) -> result"
                    )
                with need_cols[2]:
                    if st.button("删除", key=f"mod_{i}_need_del_{j}"):
                        needs.pop(j)
                        st.rerun()
            if st.button("➕ 添加依赖", key=f"mod_{i}_add_need"):
                if "needs" not in mod:
                    mod["needs"] = []
                mod["needs"].append({"name": "", "desc": ""})
                st.rerun()
            mod["needs"] = needs

            # 删除模块
            if st.button("🗑️ 删除此模块", key=f"mod_del_{i}"):
                st.session_state.modules.pop(i)
                st.rerun()

    if st.button("➕ 添加模块"):
        st.session_state.modules.append(
            {"name": "", "desc": "", "owner": "", "provides": [], "needs": []}
        )
        st.rerun()

    # --- 模块依赖图 ---
    if st.session_state.modules:
        st.divider()
        st.markdown("#### 模块依赖关系")
        st.caption("直观展示模块之间的提供/依赖关系。")
        graph_lines = []
        for mod in st.session_state.modules:
            if not mod.get("name"):
                continue
            for need in mod.get("needs", []):
                if need.get("name"):
                    graph_lines.append(
                        f"  **{need['name']}** ──提供──▶ **{mod['name']}**"
                        f"  (`{need.get('desc', '')}`)"
                    )
            for prov in mod.get("provides", []):
                if prov.get("name"):
                    graph_lines.append(
                        f"  **{mod['name']}** ──提供──▶ 外部  "
                        f"(`{prov['name']}`: {prov.get('desc', '')})"
                    )
        if graph_lines:
            st.markdown("\n".join(graph_lines))
        else:
            st.info("在模块中添加接口和依赖后，关系图会自动显示。")

        # 冲突检测
        st.markdown("#### 冲突检测")
        warnings = []
        # 检查无人负责的模块
        for mod in st.session_state.modules:
            if mod.get("name") and not mod.get("owner"):
                warnings.append(f"⚠️ 模块「{mod['name']}」没有分配负责人")
        # 检查同一人负责多个模块
        owners = [m.get("owner", "") for m in st.session_state.modules if m.get("owner")]
        for owner in set(owners):
            if owners.count(owner) > 1:
                warnings.append(f"⚠️ {owner} 负责了多个模块，确认是否合理")
        # 检查循环依赖
        mod_names = {m.get("name", "") for m in st.session_state.modules}
        for mod in st.session_state.modules:
            for need in mod.get("needs", []):
                if need.get("name") == mod.get("name"):
                    warnings.append(f"🔴 模块「{mod['name']}」依赖自己，请修正")

        if warnings:
            for w in warnings:
                st.warning(w)
        else:
            st.success("✅ 未发现明显冲突")
