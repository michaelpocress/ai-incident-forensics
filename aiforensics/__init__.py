"""aiforensics -- a forensic engine for AI incidents.

Treat AI behaviour as a first-class operational concern: reconstruct what an AI
system did, attribute a failure to a specific version change, measure the blast
radius, and export an audit-ready incident report.

The public API mirrors the four forensic stages:

    >>> from aiforensics import load_dataset, investigate, render_markdown
    >>> ds = load_dataset("examples/refund_incident/dataset.json")
    >>> forensics = investigate(ds, "INC-2026-0012")
    >>> print(render_markdown(forensics))
"""

from __future__ import annotations

from .blast_radius import BlastRadius, compute_blast_radius
from .detect import Finding, detect_incidents, evaluate_run, primary_finding
from .diff import RootCause, analyse_root_cause, diff_bundles, find_last_known_good
from .ledger import (
    SealedEntry,
    VerificationResult,
    chain_head,
    dump_ledger,
    load_ledger,
    seal_dataset,
    seal_events,
    verify_chain,
)
from .loader import DatasetError, load_dataset
from .models import (
    ActionLogEntry,
    Dataset,
    Event,
    EventStatus,
    EventType,
    ExecutionRun,
    Incident,
    IncidentStatus,
    Outcome,
    Severity,
    VersionBundle,
)
from .reconstruct import ExecutionGraph, Reconstruction, TimelineEntry, reconstruct_run
from .report import (
    IncidentForensics,
    investigate,
    render_html,
    render_json,
    render_markdown,
    to_dict,
)
from .respond import log_response
from .sdk import EvidenceRecorder, RunContext, SteppingClock
from .serialize import dataset_to_dict, dump_dataset, dumps_dataset
from .validate import CompletenessFinding, has_blocking_issues, validate_dataset

__version__ = "0.1.0"

__all__ = [
    "ActionLogEntry",
    "BlastRadius",
    "CompletenessFinding",
    # model
    "Dataset",
    "DatasetError",
    "Event",
    "EventStatus",
    "EventType",
    # instrumentation SDK
    "EvidenceRecorder",
    "ExecutionGraph",
    "ExecutionRun",
    "Finding",
    "Incident",
    "IncidentForensics",
    "IncidentStatus",
    "Outcome",
    "Reconstruction",
    "RootCause",
    "RunContext",
    "SealedEntry",
    "Severity",
    "SteppingClock",
    "TimelineEntry",
    "VerificationResult",
    "VersionBundle",
    "__version__",
    # root cause
    "analyse_root_cause",
    "chain_head",
    # blast radius
    "compute_blast_radius",
    # serialisation
    "dataset_to_dict",
    # detection
    "detect_incidents",
    "diff_bundles",
    "dump_dataset",
    "dump_ledger",
    "dumps_dataset",
    "evaluate_run",
    "find_last_known_good",
    "has_blocking_issues",
    # pipeline + reporting
    "investigate",
    # loading
    "load_dataset",
    "load_ledger",
    # response
    "log_response",
    "primary_finding",
    # reconstruction
    "reconstruct_run",
    "render_html",
    "render_json",
    "render_markdown",
    # evidence ledger
    "seal_dataset",
    "seal_events",
    "to_dict",
    # evidence quality
    "validate_dataset",
    "verify_chain",
]
