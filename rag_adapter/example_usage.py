"""Example of plugging Cognee add/cognify into an external RAG ingestion job."""

from rag_adapter.cognee_bridge import CogneeBridge, CognifyOptions


def main() -> None:
    bridge = CogneeBridge(dataset="external-rag")

    bridge.add_sync(
        [
            "Cognee can work as a memory layer for an agentic RAG stack.",
            "./data/architecture_notes.txt",
        ]
    )

    bridge.cognify_sync(
        CognifyOptions(
            chunk_size=1200,
            chunks_per_batch=50,
            incremental_loading=True,
        )
    )


if __name__ == "__main__":
    main()
