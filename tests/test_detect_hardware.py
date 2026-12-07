import os

from utah.core import OntologicalManifold, detect_hardware_target


def test_detect_hardware_override(monkeypatch):
    monkeypatch.setenv("UTAH_HARDWARE_TARGET", "m5stack")
    assert detect_hardware_target() == "m5stack"
    monkeypatch.delenv("UTAH_HARDWARE_TARGET", raising=False)
    # default without explicit override should be a non-empty string
    assert isinstance(detect_hardware_target(), str)
    assert detect_hardware_target()


def test_manifold_precipitate_pads_short_vector():
    m = OntologicalManifold(dimension=16)
    out = m.precipitate_solution(__import__("numpy").array([1.0, 2.0]))
    assert out.shape == (16,)
