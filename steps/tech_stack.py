import streamlit as st

# 场景 → 技术映射（用户只看左侧场景描述，右侧是自动匹配的技术方案）
SCENARIOS = {
    "AI / 数据分析 / 智能处理": {
        "langs": ["Python"],
        "backend": "FastAPI (Python)",
        "tip": "Python 在 AI 和数据处理领域生态最完善，几乎是大模型/AI项目的唯一选择",
    },
    "网络安全产品 / 高性能服务": {
        "langs": ["Go"],
        "backend": "Gin (Go)",
        "tip": "Go 适合写高性能、高并发的安全产品和服务端程序",
    },
    "企业级管理系统 / 大型后台": {
        "langs": ["Java"],
        "backend": "Spring Boot (Java)",
        "tip": "Java 是传统企业级项目的首选，稳定可靠",
    },
    "全栈 Web 应用（前后端都有）": {
        "langs": ["Python", "TypeScript/JavaScript"],
        "backend": "FastAPI (Python)",
        "tip": "Python 做后端 API，TypeScript 做前端界面，最常见的全栈组合",
    },
    "纯前端展示 / 工具型应用": {
        "langs": ["TypeScript/JavaScript"],
        "backend": "无独立后端",
        "tip": "只需要一个展示界面，不需要复杂后端逻辑",
    },
    "以上都不是，我要自己选": {
        "langs": [],
        "backend": "",
        "tip": "你可以自己指定每一个技术选择",
    },
}

FRONTEND_SCENARIOS = {
    "需要专业网站界面": "React",
    "简单易上手就行": "Vue",
    "不需要界面，用浏览器表格就行（Streamlit）": "无需前端",
    "不需要界面，命令行工具": "无需前端",
}

DB_SCENARIOS = {
    "存用户数据、订单、配置等结构化信息": "PostgreSQL",
    "数据量不大，越简单越好": "SQLite",
    "需要快速读取缓存数据": "Redis",
    "需要全文搜索功能": "Elasticsearch",
    "需要分析海量数据": "ClickHouse",
    "以上都不需要": "",
}

INFRA_SCENARIOS = {
    "打包成容器方便部署": "Docker",
    "多个服务需要统一管理": "Kubernetes",
    "需要反向代理和负载均衡": "Nginx",
    "用云厂商的服务器": "云服务 (AWS/阿里云/腾讯云)",
    "用自己的服务器": "自有服务器",
}


def render():
    st.subheader("技术栈选择")

    st.markdown("""
    💡 **你不需要懂技术名词。** 回答下面的问题，系统会自动帮你选好合适的技术方案。

    就像去餐厅——你不需要知道后厨用什么锅，只需要告诉服务员你想吃什么。
    """)

    # ====== 主场景选择 ======
    st.markdown("#### 你的项目主要做什么？")
    st.caption("选最贴切的一个，系统会自动推荐技术方案。")
    scenario = st.radio(
        "选择项目类型",
        list(SCENARIOS.keys()),
        key="scenario_choice",
    )

    info = SCENARIOS[scenario]
    st.success(f"📝 {info['tip']}")

    # 自动设置（如果选了预置场景）
    if scenario != "以上都不是，我要自己选":
        st.session_state.languages = info["langs"]
        st.session_state.backend_framework = info["backend"]
        with st.expander("看看系统帮你选了什么（可选）"):
            st.write(f"- 编程语言：{', '.join(info['langs']) or '根据你的选择自动匹配'}")
            st.write(f"- 后端框架：{info['backend'] or '根据你的选择自动匹配'}")
    else:
        # 自选模式
        st.warning("自选模式：以下需要你自行选择，如果看不懂可以回到上面的场景选项")
        col1, col2 = st.columns(2)
        with col1:
            langs = st.multiselect(
                "编程语言（可多选）",
                ["Python", "Go", "Java", "TypeScript/JavaScript", "Rust", "C/C++", "C#"],
                default=st.session_state.languages,
            )
            st.session_state.languages = langs
        with col2:
            backends = [
                "FastAPI (Python)", "Flask (Python)", "Django (Python)",
                "Gin (Go)", "Spring Boot (Java)", "Express (Node.js)", "无独立后端",
            ]
            be = st.selectbox(
                "后端框架",
                backends,
                index=backends.index(st.session_state.backend_framework)
                if st.session_state.backend_framework in backends else 0,
            )
            st.session_state.backend_framework = be

    st.divider()

    # ====== 前端 ======
    st.markdown("#### 你的项目需要用户界面吗？")
    st.caption("用户界面就是用户看到的网页或窗口。")
    fe_scenario = st.radio(
        "选择界面需求",
        list(FRONTEND_SCENARIOS.keys()),
        key="fe_scenario",
    )
    st.session_state.frontend_framework = FRONTEND_SCENARIOS[fe_scenario]

    st.divider()

    # ====== 数据库 ======
    st.markdown("#### 你的项目需要存储什么数据？")
    st.caption("可多选。不确定的可以不选，后面再加也行。")
    selected_db = []
    for scenario_text, db_name in DB_SCENARIOS.items():
        if db_name and st.checkbox(scenario_text, value=db_name in st.session_state.database,
                                   key=f"db_{db_name}"):
            selected_db.append(db_name)
    st.session_state.database = selected_db

    st.divider()

    # ====== 基础设施 ======
    st.markdown("#### 部署环境")
    st.caption("项目开发完成后放在哪里运行？可多选。")
    selected_infra = []
    for scenario_text, infra_name in INFRA_SCENARIOS.items():
        if infra_name and st.checkbox(scenario_text, value=infra_name in st.session_state.infra,
                                      key=f"infra_{infra_name}"):
            selected_infra.append(infra_name)
    st.session_state.infra = selected_infra
