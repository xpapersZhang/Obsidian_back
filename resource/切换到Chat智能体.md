# 任务名称

## 项目概览
- 目标：为 Typora 安装并启用社区插件系统（Typora Community Plugin），通过在 `window.html` 注入插件加载器并在用户目录准备插件文件夹或符号链接。
- 机制：启动时由 `plugins/loader.js` 读取 `loader.json` 和环境配置，按 `coreVersion` 加载对应的 `core.js` 与样式 `core.css`，并加载本地化资源。

## 目录结构
- `install_typora/download_plugin.py`：从 GitHub Release 下载 `typora-community-plugin.zip`。
- `install_typora/create_symlink.py`：将 `%AppData%\Roaming\Typora\plugins` 指向 `%UserProfile%\.typora\community-plugins` 的符号链接。
- `install_typora/copy_files.ps1`：递归复制 `plugin_files` 到 `%UserProfile%\.typora\community-plugins`。
- `install_typora/plugin_files/install.ps1`：检测 Typora 安装路径、修改 `resources\window.html` 注入 `loader.js`、建立链接并复制插件文件。
- `install_typora/plugin_files/loader.js`：运行期解析 `loader.json` 并动态加载核心脚本。
- `install_typora/plugin_files/loader.json`：核心版本与调试开关，例如 `{"coreVersion":"2.5.42","debug":false}`。
- `install_typora/plugin_files/2.5.42/`：包含 `core.js`、`core.css` 与 `locales/lang.en.json`、`lang.zh-cn.json`。
- `install_typora/cleaned_window.html`：用于对比或回退的参考 `window.html`。
- `install_typora/typora-community-plugin.zip`：已下载的插件包。

## 核心流程
- 通过注册表或手动输入确定 Typora 安装目录，定位 `resources\window.html`。
- 在 `</body></html>` 前注入：`<script src="typora://app/userData/plugins/loader.js" type="module"></script>`。
- 准备用户插件目录：将 `plugin_files` 复制到 `%UserProfile%\.typora\community-plugins`，并让 `%AppData%\Roaming\Typora\plugins` 指向该目录（符号链接或复制）。
- 启动时 `loader.js` 读取 `loader.json`，按 `coreVersion` 加载 `./2.5.42/core.js` 并设置运行环境。

## 脚本说明
- `download_plugin.py`：使用 GitHub API 获取最新 Release，匹配 `typora-community-plugin.zip` 并保存到本地。
- `create_symlink.py`：清理目标路径后创建目录符号链接；Windows 需管理员权限或开启开发者模式。
- `copy_files.ps1`：定义 `Copy-Dir` 递归复制所有文件与子目录，确保目标目录存在。
- `plugin_files/install.ps1`：
  - 检测 Typora 路径并确认；
  - 修改 `window.html` 注入加载器；
  - 创建 `%AppData%\Roaming\Typora\plugins` 到 `%UserProfile%\.typora\community-plugins` 的链接；
  - 将当前 `plugin_files` 复制到用户目录。

## 安装步骤
- 下载/更新插件包：
  - `python "e:\test_Zxd\test_trae\+test_trae_agent\install_typora\download_plugin.py"`
- 复制插件文件：
  - `powershell -ExecutionPolicy Bypass -File "e:\test_Zxd\test_trae\+test_trae_agent\install_typora\copy_files.ps1"`
- 注入并链接（推荐一键执行）：
  - `powershell -ExecutionPolicy Bypass -File "e:\test_Zxd\test_trae\+test_trae_agent\install_typora\plugin_files\install.ps1"`
- 或使用 Python 建链：
  - `python "e:\test_Zxd\test_trae\+test_trae_agent\install_typora\create_symlink.py"`

## 注意事项
- 路径硬编码：`create_symlink.py` 与 `copy_files.ps1` 中含固定用户名/盘符（例如 `sidaf`、`D:`），需改为环境变量构造：`$env:UserProfile`、`$env:AppData`。
- 权限要求：`mklink` 与 `os.symlink` 需要管理员权限或启用 Windows 开发者模式。
- 变量错误：`install.ps1` 中第 31 行使用了 `htmlPath$`，后续用的是 `$htmlPath`，应修正为：`$htmlPath = "$root\resources\window.html"`，否则无法读取文件。
- 版本兼容：升级核心版本需同步更新 `loader.json` 的 `coreVersion` 并放置对应版本目录。
- 备份建议：修改前备份原始 `window.html`，以便回退。

## 技术要点
- 模块注入：使用 `type="module"` 加载 `loader.js`，运行期利用 `Symbol.for("typora-plugin-core@v2:env")` 注入环境配置并加载核心。
- 国际化：`locales` 目录提供中英文文案，核心运行时按语言选择资源。
- 样式：`core.css` 定义工作区、提示、Ribbon、Tabs 等样式，支持暗/亮模式。

## 风险与改进建议
- 修复 `install.ps1` 的变量命名错误，确保注入成功。
- 使用环境变量统一构造路径，消除硬编码；失败时提供明确提示。
- 采用 PowerShell 原生符号链接：`New-Item -ItemType SymbolicLink -Path "$env:AppData\Typora\plugins" -Target "$env:UserProfile\.typora\community-plugins"`，并在失败时回退为目录复制。
- 安装前自动备份 `window.html` 并提供一键还原脚本。
