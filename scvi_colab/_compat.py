"""Compatibility shims that must run before scvi-tools imports pyro.

scvi-colab does not depend on torch, and torch must not be imported before
:func:`scvi_colab.install` has finished installing packages (an earlier import would pin the
old torch in the running process). So the shim is a function, called by ``install`` right
before it imports scvi-tools, instead of running at ``import scvi_colab``.
"""

from __future__ import annotations


def patch_torch_jit_script() -> None:
    """Restore ``torch.jit.script`` as a no-op if torch no longer provides it.

    torch 2.16 removed ``torch.jit.script``, but every released pyro reads it at import time
    (``pyro.distributions.util`` uses it as a lazy decorator default), so ``import pyro``, and
    with it ``import scvi``, fails with an AttributeError. Restore it as a no-op: scvi-tools
    does not use pyro's JIT. This patches a torch attribute globally, so user code that calls
    ``torch.jit.script`` gets the function back uncompiled instead of an AttributeError.

    TODO: remove once a pyro release supports torch 2.16.
    """
    try:
        import torch
    except ImportError:
        return

    if not hasattr(torch.jit, "script"):

        def _script_noop(obj=None, *args, **kwargs):
            return obj

        torch.jit.script = _script_noop
