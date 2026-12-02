from __future__ import annotations
import pandas as pd
from pathlib import Path
from gcbminputloader.util.encoding import load_csv

class Feature:

    def create(self, output_connection_string: str):
        raise NotImplementedError()

    def save(self, config: Configuration):
        pass

    def _load_data(
        self, path: [str, Path], header:bool = True, allow_nulls:bool = True,
        **kwargs: Any
    ) -> DataFrame:
        path = Path(path)
        if path.suffix.startswith(".xls"):
            data = pd.read_excel(
                path,
                header=0 if self._header else None,
                sheet_name=kwargs.get("sheet_name")
            )
        else:
            data = load_csv(
                path,
                header=0 if header else None,
                low_memory=False,
                keep_default_na=False,
                na_values=[""],
            )

        if not allow_nulls and pd.isna(data).any().agg("max"):
            raise RuntimeError(f"Error: found null values in {path}")

        return data
