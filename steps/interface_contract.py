import streamlit as st

# 用人话描述接口契约
CONTRACT_SCENARIOS = {
    "我要最标准的，大厂都在用": {
        "name": "OpenAPI (Swagger)",
        "desc": "用一份标准文档描述接口，能自动生成在线文档和代码模板",
    },
    "追求极致性能，服务间调用极其频繁": {
        "name": "Protobuf + gRPC",
        "desc": "比 OpenAPI 更快更紧凑，但写起来稍复杂",
    },
    "就我们几个人用，简单写写就行": {
        "name": "Markdown 文档",
        "desc": "纯文本写一份接口说明，没有自动校验但够用",
    },
}

VERSION_SCENARIOS = {
    "接口改了就换个地址（如 /api/v1/ 变 /api/v2/）": "URL 路径版本 (/api/v1/)",
    "地址不变，通过请求头区分版本": "请求头版本 (Header: API-Version)",
    "我们人少，改了就改了，不需要版本管理": "不做版本管理",
}


def render():
    st.subheader("接口契约——模块之间的合同")

    st.markdown("""
    ⚠️ **这是最关键的一步！**

    **什么是接口契约？** 打个比方：

    你和同事一起盖一栋楼。你负责装水管，他负责装电线。
    你们需要提前约定好：
    - 墙上哪个位置留**水管接口**
    - 哪个位置留**电线接口**
    - 接口的**口径/电压**是多少

    这个约定就是"接口契约"。只要接口对得上，你装你的水管、他拉他的电线，互不影响，最后一定接得上。

    **在程序里也一样：** 只要两个模块的接口对得上，各自内部怎么写都行，最后一定能无缝合并。

    ---

    **不懂没关系，回答下面的问题就行：**
    """)

    # 接口规范格式
    st.markdown("#### 你们的接口合同要多正式？")
    contract_scenario = st.radio(
        "选择最符合你们情况的描述",
        list(CONTRACT_SCENARIOS.keys()),
        key="contract_scenario",
    )

    contract = CONTRACT_SCENARIOS[contract_scenario]
    st.session_state.api_spec_format = contract["name"]
    st.success(f"**{contract['name']}** — {contract['desc']}")

    st.divider()

    # 版本管理
    st.markdown("#### 接口改了之后怎么办？")
    st.caption("你改了水管口径，已经接上的管子怎么办？得提前通知，给对方时间改。")
    ver_scenario = st.radio(
        "选择最符合你们情况的描述",
        list(VERSION_SCENARIOS.keys()),
        key="ver_scenario",
    )
    st.session_state.api_versioning = VERSION_SCENARIOS[ver_scenario]

    st.divider()

    # 自动文档
    st.markdown("#### 自动生成接口说明书")
    st.session_state.api_auto_doc = st.checkbox(
        "开启（推荐）— 接口改了，说明书自动跟着改",
        value=st.session_state.api_auto_doc,
    )

    st.divider()

    # 接口契约示例
    st.markdown("#### 接口合同长什么样？")
    st.caption("下面是一个示例，让你感受一下。你不需要自己写这个，下一步模块划分时会帮你生成。")
    st.code("""
接口名称：获取文档列表
地址：GET /api/v1/documents
传入参数：
  - status（文档状态，可选）
返回内容：
  - 文档列表（包含文档ID、名称、创建时间）

接口名称：上传文档
地址：POST /api/v1/documents
传入参数：
  - file（文档文件，必填）
返回内容：
  - 上传结果（成功/失败、文档ID）
    """, language="text")
    st.caption("就像快递柜的接口——你把东西放进去（传入参数），它给你一个取件码（返回内容）。格式定好了，谁用都一样。")
