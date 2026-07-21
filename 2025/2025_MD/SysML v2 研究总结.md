
temp
# SysML v2 研究总结 #SysML_v2 [[SysML_v2]]

## 1. SysML v2 最新进展

### 1.1 官方发布与规范
- **2025年7月21日**：对象管理组织（OMG）最终批准并发布了SysML v2.0、KerML 1.0以及SysML v2 API规范。
- **官方发布库**：SysML v2的最新规范文档、示例模型和模型库可在GitHub仓库 `https://github.com/Systems-Modeling/SysML-v2-Release` 获取。

### 1.2 核心特性与改进
- **文本化建模语言**：SysML v2引入了文本化建模语言，与传统的图形化建模并存，提供更灵活的建模方式。
- **增强的精确性与自动化**：旨在提高系统建模的精确性，并支持更高级别的自动化。
- **改进的互操作性**：SysML v2提供了更好的互操作性，促进团队间无缝数据共享。
- **与DevOps集成**：新的模型存储格式可以直接集成到基于Git的版本控制、DevOps和DevSecOps流程中。

### 1.3 行业关注与应用
- 西门子（Siemens）和PTC等主流厂商已开始关注并讨论SysML v2，表明其在行业内的重要性及潜在应用前景。

## 2. 主流厂商系统建模工具对SysML v2的支持

### 2.1 概述
- SysML v2规范旨在提供更好的工具支持，实现更高级的功能和能力。
- SysML v2引入了标准应用程序编程接口（API），支持与其他工具和应用程序的互操作性，涵盖数字工程领域。
- 许多工具供应商，包括西门子（Siemens）等，正在积极开发和更新其平台以支持SysML v2。
- 存在一些开源和商业工具已经开始支持SysML v2，例如Eclipse SysON。

### 2.2 主流厂商支持情况及特色功能

#### 2.2.1 Dassault Systèmes (No Magic) - Cameo Systems Modeler
- **支持情况**：Cameo Systems Modeler是一款强大的建模工具，支持SysML v2和SysML v1。
- **特色功能**：
    - 提供全面的系统建模环境。
    - 支持SysML需求模型和需求图，以及需求可追溯性。
    - 预定义满足（satisfy）等功能。
    - CATIA Magic和No Magic产品组合的更新中包含了改进和错误修复。
    - 正在开发CATIA SysML v2早期体验版本。

#### 2.2.2 IBM - IBM Engineering Systems Design Rhapsody
- **支持情况**：IBM Engineering Systems Design Rhapsody（新版Rhapsody Systems Engineering）支持SysML v2标准。
- **特色功能**：
    - 支持先进的工程实践、现代用户体验和高效的工作流程。
    - 提供SysML v2和其他数据及工作流API。
    - 帮助用户以图形方式设计复杂系统。
    - 强调测试管理和工作流管理。

#### 2.2.3 Siemens - Teamcenter
- **支持情况**：西门子正在积极开发和更新其平台以支持SysML v2，并已有一些工具可用。
- **特色功能**：
    - 旨在通过SysML v2增强建模能力，实现与PLM（产品生命周期管理）的无缝集成。
    - 改进了互操作性。

#### 2.2.4 Intercax - Syndeia
- **支持情况**：Syndeia是首批集成SysML v2 API的商业工具之一，Syndeia 3.4版本（2021年发布）已包含对SysML v2 API的支持。
- **特色功能**：
    - 专注于数字线程和多工具集成。
    - 能够连接和同步不同工程工具之间的数据。

#### 2.2.5 Tom Sawyer Software - Tom Sawyer SysML v2 Viewer
- **支持情况**：提供SysML v2模型查看器。
- **特色功能**：
    - 强大的可视化功能，用于探索和交互SysML v2模型。
    - 支持符合SysML v2 API的存储库。

#### 2.2.6 Eclipse - SysON
- **支持情况**：Eclipse SysON是一个开源、基于Web的MBSE建模工具，用于编辑SysML v2模型。
- **特色功能**：
    - 允许定义自定义形状、视觉样式和SysML v2元素的自定义工具，无需分叉工具。
    - 支持SysML v2的文本化表示，作为模型的附加视图，便于不同用户和工具之间交换模型内容。


