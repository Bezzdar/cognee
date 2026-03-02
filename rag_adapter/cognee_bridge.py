"""Lightweight bridge to reuse Cognee add/cognify inside external RAG systems.

This module is intentionally tiny and framework-agnostic:
- No hard dependency on FastAPI/CLI
- Exposes a small Python API you can import from another project
- Keeps async and sync entrypoints
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Optional, Sequence, Union

import cognee


DataInput = Union[str, Path]


@dataclass
class CognifyOptions:
    """Options forwarded to ``cognee.cognify`` with sane defaults for RAG embedding flows."""

    datasets: Optional[Sequence[str]] = None
    chunk_size: Optional[int] = None
    chunks_per_batch: Optional[int] = None
    run_in_background: bool = False
    incremental_loading: bool = True


class CogneeBridge:
    """Small adapter that can be plugged into a custom RAG ingestion pipeline.

    Typical usage in another repository:
        bridge = CogneeBridge(dataset="my_rag_corpus")
        bridge.add_sync(["doc1 text", Path("./whitepaper.pdf")])
        bridge.cognify_sync()
    """

    def __init__(self, dataset: Optional[str] = None) -> None:
        self.dataset = dataset

    async def add(self, items: Iterable[DataInput]) -> list:
        """Add raw data items (text or file paths) into Cognee storage."""
        results = []
        for item in items:
            payload = str(item)
            result = await cognee.add(payload, dataset_name=self.dataset)
            results.append(result)
        return results

    async def cognify(self, options: Optional[CognifyOptions] = None):
        """Run cognify over configured dataset or provided options datasets."""
        options = options or CognifyOptions()
        datasets = options.datasets
        if datasets is None and self.dataset:
            datasets = [self.dataset]

        return await cognee.cognify(
            datasets=datasets,
            chunk_size=options.chunk_size,
            chunks_per_batch=options.chunks_per_batch,
            run_in_background=options.run_in_background,
            incremental_loading=options.incremental_loading,
        )

    def add_sync(self, items: Iterable[DataInput]) -> list:
        """Synchronous wrapper for environments without explicit async lifecycle."""
        return asyncio.run(self.add(items))

    def cognify_sync(self, options: Optional[CognifyOptions] = None):
        """Synchronous wrapper around ``cognify``."""
        return asyncio.run(self.cognify(options))
