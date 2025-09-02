from __future__ import annotations

from datetime import datetime
from typing import Dict, Any, List

from mus1.plugins.base_plugin import BasePlugin
from mus1.core.metadata import PluginMetadata, ExperimentMetadata, ProjectState


class MoSeq2Importer(BasePlugin):
    def plugin_self_metadata(self) -> PluginMetadata:
        return PluginMetadata(
            name="MoSeq2Importer",
            date_created=datetime.now(),
            version="0.1.0",
            description="Imports MoSeq2 results into MUS1 experiments.",
            author="MUS1 Team",
            readable_data_formats=["moseq2_outputs"],
            analysis_capabilities=["import_moseq2"],
            plugin_type="importer",
        )

    def readable_data_formats(self) -> List[str]:
        return ["moseq2_outputs"]

    def analysis_capabilities(self) -> List[str]:
        return ["import_moseq2"]

    def validate_experiment(self, experiment: ExperimentMetadata, project_state: ProjectState) -> None:
        return None

    def analyze_experiment(self, experiment: ExperimentMetadata, data_manager, capability: str) -> Dict[str, Any]:
        return {"status": "failed", "error": "Not implemented in scaffold", "capability_executed": capability}


