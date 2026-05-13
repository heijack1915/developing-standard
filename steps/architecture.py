import streamlit as st

# 用人话描述架构模式
ARCH_SCENARIOS = {
    "1-3个人，快速做出来就行": {
        "name": "单体架构",
        "desc": "所有功能做在一个程序里，就像一间大通铺——大家住一起，沟通方便",
        "comm": "函数直接调用",
        "data": "共享数据库",
    },
    "4人以上，每人负责不同的功能模块": {
        "name": "微服务架构",
        "desc": "每个功能做成独立的小程序，就像各自住单间——互不打扰，通过电话沟通",
        "comm": "REST API (HTTP)",
        "data": "每个服务独立数据库",
    },
    "不长期运行，来了任务就处理": {
        "name": "Serverless",
        "desc": "不需要自己管服务器，有人来请求就自动处理，按使用量付费",
        "comm": "事件触发",
        "data": "按需使用",
    },
}


def render():
    st.subheader("架构与分工方式")

    st.markdown("""
    💡 **架构 = 你的团队怎么分工协作。**

    打个比方：盖一栋楼——
    - **大家一起搬砖盖一栋楼** → 所有功能做在一个程序里（单体架构）
    - **每人负责一层，各盖各的** → 每个功能做独立的小程序（微服务架构）

    人少就选第一种，简单直接；人多就选第二种，各干各的互不干扰。
    """)

    # 架构模式
    st.markdown("#### 你们团队怎么分工？")
    arch_scenario = st.radio(
        "选择最符合你们情况的描述",
        list(ARCH_SCENARIOS.keys()),
        key="arch_scenario",
    )

    arch = ARCH_SCENARIOS[arch_scenario]
    st.session_state.arch_pattern = arch["name"]
    st.session_state.comm_style = arch["comm"]
    st.session_state.data_strategy = arch["data"]

    st.success(f"""
    **{arch['name']}** — {arch['desc']}

    系统自动帮你设定：
    - 模块间沟通方式：{arch['comm']}
    - 数据存储方式：{arch['data']}
    """)

    st.divider()

    # 补充说明
    st.markdown("#### 分工的核心原则")
    st.markdown("""
    不管选哪种方式，分工的核心原则只有一条：

    > **每个人只改自己的代码，不碰别人的代码。**
    > **模块之间通过"接口"（也就是合同）来沟通，不走后门。**

    这样你改你的、他改他的，合并的时候才不会打架。

    下一步"模块划分"就是来定义谁负责什么、接口怎么定的。
    """)
