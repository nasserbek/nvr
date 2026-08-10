from queue import Queue
from dataclasses import dataclass
from typing import Any
from enum import Enum
from enums import CommandType, NotifyTarget


@dataclass(slots=True)
class Command:
    command: CommandType
    value: Any = None


command_queue = Queue()