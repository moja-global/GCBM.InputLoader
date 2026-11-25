from __future__ import annotations
from gcbminputloader.project.feature.growthcurvefeature import GrowthCurveFeature

class HistoricGrowthCurveFeature(GrowthCurveFeature):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._config_section = "historic_growth_curves"

    def _get_gc_name(self, *args, **kwargs) -> str:
        return f"historic_{super()._get_gc_name(*args, **kwargs)}"

    def _load_growth_curves(self, *args, **kwargs) -> dict[str, int]:
        return super()._load_growth_curves(*args, **kwargs, historic=True)
