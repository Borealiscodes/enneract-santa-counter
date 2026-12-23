def apply_costume(prompt_text: str, role_tag: str, registry: tuple[str, ...]) -> tuple[str, tuple[str, ...], str]:
    conditioned = f"{role_tag} {prompt_text}"
    audit_flag = "UNESTABLISHED // QUALIA-ZERO"
    return conditioned, registry, audit_flag
