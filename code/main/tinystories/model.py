"""GPT-Neo configuration and tied-weight-aware parameter accounting."""

from transformers import GPTNeoConfig


def build_config(n_layer, d_model, n_head, window_size=256, ctx=512, vocab=50257,
                 max_position_embeddings=2048, intermediate_size=None):
    """Build GPTNeoConfig from dimensions; ctx is training length, not positions."""
    if min(n_layer, d_model, n_head, window_size, ctx, vocab) <= 0:
        raise ValueError("Model dimensions must be positive")
    if d_model % n_head or ctx > max_position_embeddings:
        raise ValueError("Width must be divisible by heads and ctx must fit positional capacity")
    layout = ["global" if index % 2 == 0 else "local" for index in range(n_layer)]
    return GPTNeoConfig(
        num_layers=n_layer, hidden_size=d_model, num_heads=n_head,
        attention_types=[[layout, 1]], window_size=window_size,
        max_position_embeddings=max_position_embeddings, vocab_size=vocab,
        intermediate_size=intermediate_size, activation_function="gelu_new",
        resid_dropout=0.0, embed_dropout=0.0, attention_dropout=0.0,
        classifier_dropout=0.0, tie_word_embeddings=True, use_cache=False,
        bos_token_id=min(50256, vocab - 1), eos_token_id=min(50256, vocab - 1),
        training_sequence_length=ctx,
    )


def count_params(model):
    """Return total and non_embedding unique parameters (token + position excluded)."""
    embeddings = {id(model.get_input_embeddings().weight), id(model.transformer.wpe.weight)}
    params = {id(parameter): parameter for parameter in model.parameters()}
    return {
        "total": sum(parameter.numel() for parameter in params.values()),
        "non_embedding": sum(p.numel() for key, p in params.items() if key not in embeddings),
    }
