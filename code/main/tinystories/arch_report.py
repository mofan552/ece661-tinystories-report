"""Report original and backbone-matched architectures without downloading weights."""

import json

from transformers import GPTNeoForCausalLM

from tinystories.model import build_config, count_params

ARCHITECTURES = {"arch_ref": (8, 256), "arch_deep_narrow": (14, 224),
                 "arch_shallow_wide": (4, 304)}
# Keep the original total-matched cohort stable for existing callers.
BACKBONE_ARCHITECTURES = {"arch_deep_backbone": (14, 192),
                          "arch_shallow_backbone": (4, 368)}


def architecture_report(name, n_layer, d_model):
    """Return unique parameter counts and estimated training FLOPs/token for dimensions."""
    model = GPTNeoForCausalLM(build_config(n_layer, d_model, 16))
    counts = count_params(model)
    # Dense projections (including tied output projection) + attention QK/AV.
    # 6N omits positional lookup weights; local/global effective lengths differ.
    dense = 6 * (counts["total"] - model.transformer.wpe.weight.numel())
    attention = sum(12 * d_model * (512 if i % 2 == 0 else 256) for i in range(n_layer))
    return {"architecture": name, **counts, "embedding": counts["total"] - counts["non_embedding"],
            "flops_per_token": dense + attention,
            "flops_definition": "analytical training forward+backward; dense 6N plus QK/AV with effective global=512/local=256; excludes elementwise ops and masked dense-kernel overhead; not measured"}


def main():
    """Print one JSON parameter/FLOPs report per architecture and return success."""
    for name, (layers, width) in (ARCHITECTURES | BACKBONE_ARCHITECTURES).items():
        print(json.dumps(architecture_report(name, layers, width), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
