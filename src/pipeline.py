"""Main pipeline - simplified version."""

import logging
from pathlib import Path

from .ingestion import DataLoader, DataValidator
from .transform import DataTransformer
from .analysis import SalesAnalyzer
from .report import ReportGenerator

logger = logging.getLogger(__name__)


class Pipeline:
    """Simplified pipeline."""
    
    def __init__(self, config_path='config/settings.yaml'):
        self.loader = DataLoader()
        self.validator = DataValidator()
        self.transformer = DataTransformer()
        self.analyzer = SalesAnalyzer()
        self.reporter = ReportGenerator()
        
    def run(self, input_path, output_format='xlsx'):
        """Run pipeline."""
        df = self.loader.load(input_path)
        df = self.transformer.clean(df)
        results = self.analyzer.analyze(df)
        return self.reporter.generate(results, output_format)
