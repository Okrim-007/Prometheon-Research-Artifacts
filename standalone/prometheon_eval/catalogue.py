"""Which archived run directories form which series (the only place where directory labels are listed)."""

PIPELINE = {
    "GPT-4.1-mini (freeze-2)": ["gpt_official_x5"],
    # repetition 5, TEST-4..13, was run under a separate label after a provider quota interruption
    "GPT-4.1-mini (freeze-3)": ["gpt_official_x5_freeze3", "gpt_official_x5_freeze3_rep5"],
    "Claude Sonnet 4.5": ["sonnet_official_x5", "sonnet_official_rep4_TEST13", "sonnet_official_rep5"],
    "Claude Haiku 4.5 (freeze-2)": ["haiku_official_x5"],
    "GPT-4.1-mini (freeze-4)": ["gpt_official_x5_freeze4"],
    "Claude Haiku 4.5 (freeze-4)": ["haiku_official_x5_freeze4"],
    "Claude Sonnet 4.5 (freeze-4)": ["sonnet_official_x5_freeze4"],
}
BASELINE = {
    "GPT-4.1-mini": "baseline_gpt_x5",
    "Claude Haiku 4.5": "baseline_haiku_x5",
    "Claude Sonnet 4.5": "baseline_sonnet_x5",
}
ABLATION = {  # TEST-4 with the standard-library constraint
    "Claude Sonnet 4.5": "ablation_T4_stdlib_sonnet_x5",
    "Claude Haiku 4.5": "ablation_T4_stdlib_haiku_x5",
}
TESTS = [f"TEST-{i}" for i in range(1, 14)]


def pipeline_labels() -> list[str]:
    return [label for labels in PIPELINE.values() for label in labels]


def all_labels() -> list[str]:
    return pipeline_labels() + list(ABLATION.values()) + list(BASELINE.values())
