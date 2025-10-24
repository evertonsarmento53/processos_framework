"""
Tratamento de dados - classe exportada como TratamentoBase para compatibilidade
com imports existentes.
"""
from typing import List, Dict, Any, Optional
import pandas as pd


class TratamentoBase:
    """
    Operações de tratamento de dados.

    Métodos:
    - limpar_dados(df): remove NaNs e duplicados.
    - normalizar_dados(df, cols): normalização min-max.
    - summary(df): retorna estatísticas básicas.
    """

    def limpar_dados(self, df: pd.DataFrame) -> pd.DataFrame:
        if df is None:
            return pd.DataFrame()
        return df.drop_duplicates().dropna()

    def normalizar_dados(self, df: pd.DataFrame, cols: Optional[List[str]] = None) -> pd.DataFrame:
        if df is None:
            return pd.DataFrame()
        df = df.copy()
        cols = cols or list(df.select_dtypes(include="number").columns)
        for c in cols:
            if c not in df.columns:
                continue
            mn = df[c].min()
            mx = df[c].max()
            if pd.isna(mn) or pd.isna(mx) or mx == mn:
                continue
            df[c] = (df[c] - mn) / (mx - mn)
        return df

    def summary(self, df: pd.DataFrame) -> Dict[str, Any]:
        if df is None or df.empty:
            return {}
        return {
            "shape": df.shape,
            "columns": list(df.columns),
            "dtypes": df.dtypes.astype(str).to_dict(),
            "head": df.head(3).to_dict(orient="records"),
        }

    def info(self) -> Dict[str, Any]:
        return {"tipo": "tratamento", "classe": "TratamentoBase"}