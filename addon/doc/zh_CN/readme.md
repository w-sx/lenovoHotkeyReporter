# 联想热键播报

**联想热键播报** 是一个专为触发厂商硬件无障碍服务而设计的 NVDA 全局插件。

为了实现这一目的，插件内部集成了一个名为 **LAB（Lenovo Accessibility Bridge）** 的轻量子组建。LAB 会在后台拉起一个极小的原生代理进程（`Narrator.exe`）来模拟 Windows 讲述人。它完全基于底层 Win32 API 编写，抛弃了 C 运行时（CRT）与 Python 负担；内置命名互斥锁（`Local\\LenovoNarratorSpoofMutex`）实现严格的单实例防重，并通过 `Sleep(INFINITE)` 保持绝对的零 CPU 占用。

## 功能特性

* **无缝生命周期**：随 NVDA 自动拉起，随插件退出自动清理。
* **极致轻量桥接**：随附的底层代理仅约 3KB，CPU 占用率为 0%。
* **单实例防重**：自动避免后台代理进程重复堆叠。
* **清晰标识**：内嵌自定义任务管理器进程描述，避免与系统原生讲述人混淆。

## LAB 文件夹结构与源码说明

插件内部包含一个 `LAB` 文件夹，其中包含以下文件：

* **源码文件：**
* `build.bat`：用于 MinGW 的编译脚本。
* `Narrator.c`：使用 Win32 API 编写的纯 C 源码。
* `version.rc`：定义任务管理器进程描述的资源脚本。

* **构建产物：**
* `Narrator.exe`：编译好的原生可执行文件。
* `version.res`：编译好的资源目标文件。

若您的环境已安装 MinGW，可直接删除随附的二进制（`Narrator.exe`）与资源文件（`version.res`），双击 `build.bat` 即可自行重新构建该底层组件。