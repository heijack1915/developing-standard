import streamlit as st

# Git 平台
GIT_PLATFORMS = {
    "长亭 GitLab (git.in.chaitin.net)": {
        "type": "GitLab",
        "url": "git.in.chaitin.net",
        "mr_name": "Merge Request",
        "note": "公司内部代码仓库，所有项目代码存放于此",
    },
    "GitLab (自建/其他)": {
        "type": "GitLab",
        "url": "",
        "mr_name": "Merge Request",
        "note": "自己公司或团队的 GitLab 服务器",
    },
    "GitHub": {
        "type": "GitHub",
        "url": "github.com",
        "mr_name": "Pull Request",
        "note": "全球最大的代码托管平台",
    },
    "暂不确定": {
        "type": "",
        "url": "",
        "mr_name": "Merge Request",
        "note": "后续再配置",
    },
}

# 分支策略用人话描述
BRANCH_SCENARIOS = {
    "简单直接：每个人从主线拉分支，做完就合回去": {
        "name": "GitHub Flow",
        "desc": "最简单的方式。main 是主线，每做一个功能就拉一个分支，做完合回去。",
    },
    "严格规范：有开发分支、功能分支、发布分支，流程多但稳妥": {
        "name": "Git Flow",
        "desc": "适合大型项目、需要同时维护多个版本的情况。",
    },
    "我们是小团队，直接在主线上改": {
        "name": "Trunk-Based",
        "desc": "极少分支，频繁提交到主线。适合 1-2 人小团队。",
    },
}

# 提交信息格式
COMMIT_SCENARIOS = {
    "规范格式（推荐）：feat: 新功能 / fix: 修bug / docs: 改文档": "Conventional Commits",
    "随便写，说清楚改了什么就行": "自由格式",
}

# 目录结构
DIR_SCENARIOS = {
    "按模块分（推荐）：每个人一个文件夹，互不干扰": "按功能分目录（推荐）",
    "按层级分：所有接口放一起，所有逻辑放一起": "按层分目录（传统）",
    "每个人一个独立项目（微服务）": "微服务独立仓库",
}


def render():
    st.subheader("代码管理与规范")

    st.markdown("""
    💡 **这一步定的是：代码放在哪、怎么管理版本、怎么避免互相覆盖。**

    用人话说就是——
    - 你们的草稿箱放在哪个网盘上？
    - 每个人怎么建自己的文件夹？
    - 改完东西怎么通知其他人？
    """)

    # ====== Git 平台 ======
    st.markdown("#### 代码放在哪里？")
    st.caption("所有代码统一放在一个平台上，大家都能看到和下载。")
    git_platform = st.radio(
        "选择代码托管平台",
        list(GIT_PLATFORMS.keys()),
        key="git_platform_choice",
    )
    platform_info = GIT_PLATFORMS[git_platform]
    st.session_state.git_platform = git_platform
    st.session_state.git_platform_type = platform_info["type"]
    st.session_state.git_platform_url = platform_info["url"]
    st.session_state.mr_name = platform_info["mr_name"]

    # 长亭 GitLab 专属配置
    if "长亭" in git_platform:
        st.success(f"""
        **长亭 GitLab** 已选中。系统会自动配置以下内容：
        - 代码仓库地址：`git.in.chaitin.net`
        - 合并方式：{platform_info['mr_name']}（简称 MR）
        - 分支命名：`feat/功能名`、`fix/问题描述`
        - MR 提交后至少 1 人审核才能合并
        """)
    else:
        st.info(platform_info["note"])

    st.divider()

    # ====== 分支策略 ======
    st.markdown("#### 代码版本怎么管理？")
    st.caption("""
    **什么是分支？** 就像你写报告——先复制一份草稿，在草稿上改，
    改好了再把草稿的内容替换到正式版上。分支就是"草稿"，主线就是"正式版"。
    每个人在自己的草稿（分支）上改，不会影响别人的草稿，改好了再合并到正式版。
    """)
    branch_scenario = st.radio(
        "选择最符合你们情况的描述",
        list(BRANCH_SCENARIOS.keys()),
        key="branch_scenario",
    )
    branch = BRANCH_SCENARIOS[branch_scenario]
    st.session_state.git_branch_strategy = branch["name"]
    st.success(f"**{branch['name']}** — {branch['desc']}")

    st.divider()

    # ====== 提交格式 ======
    st.markdown("#### 每次提交代码写什么说明？")
    st.caption("每次保存代码时写一句话说明改了什么，方便其他人看到。")
    commit_scenario = st.radio(
        "选择提交说明的格式",
        list(COMMIT_SCENARIOS.keys()),
        key="commit_scenario",
    )
    st.session_state.commit_format = COMMIT_SCENARIOS[commit_scenario]

    st.divider()

    # ====== 目录结构 ======
    st.markdown("#### 代码文件怎么组织？")
    st.caption("就像每个人的工位——东西放在固定位置，找起来方便，也不会拿错别人的东西。")
    dir_scenario = st.radio(
        "选择目录组织方式",
        list(DIR_SCENARIOS.keys()),
        key="dir_scenario",
    )
    st.session_state.dir_structure = DIR_SCENARIOS[dir_scenario]

    if "按模块" in dir_scenario:
        st.code("""
项目目录/
├── 模块A/           ← 张三只改这个文件夹
│   ├── api/         ← 对外接口
│   ├── service/     ← 业务逻辑
│   └── tests/       ← 测试
├── 模块B/           ← 李四只改这个文件夹
│   ├── api/
│   ├── service/
│   └── tests/
├── common/          ← 大家共用的工具
└── main.py          ← 程序入口
        """, language="text")

    # ====== 命名风格 ======
    st.divider()
    st.markdown("#### 文件和变量命名风格")
    st.caption("统一命名风格，看别人的代码像看自己的一样。")
    naming = st.selectbox(
        "选择命名风格",
        [
            "下划线风格（user_service）— Python/Rust 推荐",
            "驼峰风格（userService）— Java/TypeScript 推荐",
            "短横线风格（user-service）— 文件名/网址 推荐",
        ],
        key="naming_choice",
    )
    st.session_state.naming_style = naming.split("（")[1].split("）")[0] + " (" + naming.split("—")[0].strip().split("（")[0].strip() + ")"

    # ====== 代码检查工具 ======
    st.divider()
    st.markdown("#### 代码自动检查")
    st.caption("提交代码时自动检查格式对不对，不对就不让提交。像语法检查器一样。")
    st.session_state.linter = st.text_input(
        "使用的检查工具（不确定可以留空）",
        value=st.session_state.linter,
        placeholder="例如：ruff / eslint",
    )
