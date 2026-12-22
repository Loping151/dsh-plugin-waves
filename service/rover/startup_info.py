"""启动耗时。启动完成前为 None, 上游据此区分首次启动与运行中重载。"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class CoreStartupInfo:
    duration: Optional[float] = None


core_startup_info = CoreStartupInfo()
