import os
import subprocess
import globalPluginHandler
import addonHandler

#addonHandler.initTranslation()

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self, *args, **kwargs):
        super(GlobalPlugin, self).__init__(*args, **kwargs)
        self.spoof_process = None
        self.start_spoof_process()

    def start_spoof_process(self):
        try:
            # 获取当前 globalPlugins 所在的目录
            plugin_dir = os.path.dirname(__file__)
            exe_path = os.path.join(plugin_dir, "LAB", "Narrator.exe")

            if os.path.exists(exe_path):
                # 使用 subprocess 在后台静默启动
                # CREATE_NO_WINDOW 确保不会弹出任何控制台黑窗
                self.spoof_process = subprocess.Popen(
                    [exe_path],
                    creationflags=subprocess.CREATE_NO_WINDOW
                )
        except Exception:
            # 记录或忽略异常，避免影响 NVDA 正常运行
            pass

    def terminate(self):
        # 当 NVDA 退出或插件被禁用/卸载时清理进程
        if self.spoof_process:
            try:
                # 尝试优雅关闭
                self.spoof_process.terminate()
                self.spoof_process.wait(timeout=2)
            except Exception:
                # 如果没能正常退出，强制杀死
                try:
                    self.spoof_process.kill()
                except Exception:
                    pass
        super(GlobalPlugin, self).terminate()