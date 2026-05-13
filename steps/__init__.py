from steps.project_info import render as step_01
from steps.tech_stack import render as step_02
from steps.architecture import render as step_03
from steps.interface_contract import render as step_04
from steps.module_division import render as step_05
from steps.code_standards import render as step_06
from steps.observability import render as step_07
from steps.cicd import render as step_08
from steps.security import render as step_09
from steps.feature_flags import render as step_10
from steps.compatibility import render as step_11
from steps.documentation import render as step_12

STEPS = [
    ("项目信息", "项目名称、描述、团队成员", step_01),
    ("技术栈", "开发语言、框架、数据库、基础设施", step_02),
    ("架构模式", "单体/微服务/Serverless，服务间通信方式", step_03),
    ("接口契约", "模块间如何通信——这是分工后能无缝合并的关键", step_04),
    ("模块划分与分工", "定义模块、分配负责人、明确模块间依赖", step_05),
    ("代码规范", "目录结构、命名、Git 分支、提交格式", step_06),
    ("可观测性", "日志、监控指标、链路追踪、告警", step_07),
    ("CI/CD 流水线", "自动化构建、测试、部署流程", step_08),
    ("安全要求", "认证授权、敏感数据、安全审查", step_09),
    ("特性开关", "是否使用 Feature Flag 做灰度发布", step_10),
    ("兼容性与废弃", "向后兼容要求、接口废弃策略", step_11),
    ("文档与协作", "必须产出的文档、评审流程", step_12),
]
