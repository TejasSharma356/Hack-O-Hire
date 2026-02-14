from abc import ABC, abstractmethod
from typing import List, Generator
from .schemas import NormalizedLog, FeatureVector, Alert, Incident

class LogParser(ABC):
    @abstractmethod
    def parse(self, raw_log: str) -> NormalizedLog:
        """Parses a raw log string into a NormalizedLog object."""
        pass

class IngestionPipeline(ABC):
    @abstractmethod
    def ingest(self, source: str) -> Generator[NormalizedLog, None, None]:
        """Ingests logs from a source and yields NormalizedLog objects."""
        pass

class FeatureExtractor(ABC):
    @abstractmethod
    def extract(self, logs: List[NormalizedLog]) -> List[FeatureVector]:
        """Extracts features from a list of logs."""
        pass

class Detector(ABC):
    @abstractmethod
    def detect(self, features: List[FeatureVector]) -> List[Alert]:
        """Detects anomalies from feature vectors and returns Alerts."""
        pass

class CorrelationEngine(ABC):
    @abstractmethod
    def correlate(self, alerts: List[Alert]) -> List[Incident]:
        """Correlates alerts into Incidents."""
        pass
