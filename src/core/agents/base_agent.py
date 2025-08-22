from abc import ABC, abstractmethod

class BaseAgent(ABC):

    def __init__(self, model: str) -> None:
        self.model = model

    def invoke(self, message: str) -> str:
        self._invoke(message=message)

    @abstractmethod
    def _invoke(self, message: str) -> str:
        pass

    def stream(self, message: str) -> str:
        self._stream(message=message)

    @abstractmethod
    def _stream(self, message: str) -> str:
        pass