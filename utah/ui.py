# [utahML/utah/ui.py]
"""
Utah UI layer: OmniGlass (intent projection), UtahNotebook (project compiler),
and UtahFlux (desktop GUI flux runtime with tkinter backend).
"""
from __future__ import annotations

import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from typing import Any, Callable, Dict, List, Optional, Tuple, Union

try:
    from PIL import Image, ImageTk

    _PIL_AVAILABLE = True
except ImportError:
    Image = None  # type: ignore[misc, assignment]
    ImageTk = None  # type: ignore[misc, assignment]
    _PIL_AVAILABLE = False


class FluxKnowledgeBridge:
    """Base class for chatbot knowledge backends used by UtahFlux apps."""

    def query(self, user_message: str) -> str:
        raise NotImplementedError


class LocalKnowledgeBridge(FluxKnowledgeBridge):
    """
    Ground responses in locally indexed repository files plus Akashic precipitation.
    """

    def __init__(self, workspace_root: str = ".") -> None:
        from .akashic_matrix import AkashicResonanceMatrix
        from .directives import RepositoryContextHarvester

        self.harvester = RepositoryContextHarvester(workspace_root=workspace_root)
        self.akashic = AkashicResonanceMatrix()
        self._indexed = False

    def index(self, extensions: Optional[List[str]] = None) -> int:
        count = self.harvester.assimilate_local_environment(extensions)
        self._indexed = count > 0
        return count

    def query(self, user_message: str) -> str:
        if not self._indexed:
            self.index()
        context_blocks = self.harvester.extract_relevant_context_blocks(user_message)
        context_preview = "\n".join(context_blocks[:3]) if context_blocks else "(no local context)"
        precipitated = self.akashic.precipitate_knowledge(user_message)
        return (
            f"{precipitated}\n\n"
            f"[LOCAL CONTEXT — {len(context_blocks)} block(s)]\n"
            f"{context_preview[:1200]}"
        )


class CloudKnowledgeBridge(FluxKnowledgeBridge):
    """
    Query a remote knowledge API. Falls back to Akashic precipitation when offline.
    """

    def __init__(
        self,
        endpoint_url: str,
        api_key: Optional[str] = None,
        timeout_seconds: float = 30.0,
    ) -> None:
        self.endpoint_url = endpoint_url.rstrip("/")
        self.api_key = api_key or os.environ.get("UTAH_CLOUD_KB_API_KEY")
        self.timeout_seconds = timeout_seconds

    def query(self, user_message: str) -> str:
        import json
        import urllib.error
        import urllib.request

        payload = json.dumps({"query": user_message}).encode("utf-8")
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        request = urllib.request.Request(
            f"{self.endpoint_url}/query",
            data=payload,
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                body = json.loads(response.read().decode("utf-8"))
            if isinstance(body, dict):
                return str(body.get("answer") or body.get("result") or body)
            return str(body)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            from .akashic_matrix import AkashicResonanceMatrix

            fallback = AkashicResonanceMatrix().precipitate_knowledge(user_message)
            return (
                f"[CLOUD OFFLINE — {exc.__class__.__name__}]\n"
                f"{fallback}\n\n"
                "Configure UTAH_CLOUD_KB_API_KEY and a reachable endpoint, "
                "or use LocalKnowledgeBridge for fully offline mode."
            )


class UtahFlux:
    """
  Intent-driven desktop GUI flux layer (tkinter backend).

  Build project managers, image generators, and knowledge chatbots by declaring
  widgets and binding utahML backends.
    """

    def __init__(
        self,
        title: str,
        intent: str = "",
        width: int = 900,
        height: int = 640,
    ) -> None:
        self.title = title
        self.intent = intent
        self.width = width
        self.height = height
        self._fields: Dict[str, Any] = {}
        self._widgets: List[Dict[str, Any]] = []
        self._root: Optional[tk.Tk] = None
        self._tk_refs: Dict[str, Any] = {}
        self._nexus: Any = None

    def bind_nexus(self, nexus: Any) -> "UtahFlux":
        """Attach a UtahSingularityNexus for Formon / multimodal cycles."""
        self._nexus = nexus
        return self

    def text_input(
        self,
        label: str,
        key: str,
        default: str = "",
        width: int = 48,
    ) -> "UtahFlux":
        self._fields[key] = default
        self._widgets.append(
            {"type": "text_input", "label": label, "key": key, "width": width}
        )
        return self

    def multiline_input(self, label: str, key: str, height: int = 4) -> "UtahFlux":
        self._fields[key] = ""
        self._widgets.append(
            {
                "type": "multiline_input",
                "label": label,
                "key": key,
                "height": height,
            }
        )
        return self

    def multiline_output(self, label: str, key: str, height: int = 12) -> "UtahFlux":
        self._fields[key] = ""
        self._widgets.append(
            {
                "type": "multiline_output",
                "label": label,
                "key": key,
                "height": height,
            }
        )
        return self

    def dropdown(
        self,
        label: str,
        key: str,
        options: List[str],
        default: Optional[str] = None,
    ) -> "UtahFlux":
        default_val = default or (options[0] if options else "")
        self._fields[key] = default_val
        self._widgets.append(
            {
                "type": "dropdown",
                "label": label,
                "key": key,
                "options": options,
            }
        )
        return self

    def button(
        self,
        label: str,
        on_click: Callable[["UtahFlux"], None],
        key: Optional[str] = None,
    ) -> "UtahFlux":
        self._widgets.append(
            {"type": "button", "label": label, "key": key or label, "on_click": on_click}
        )
        return self

    def status_bar(self, key: str = "status") -> "UtahFlux":
        self._fields[key] = "Ready."
        self._widgets.append({"type": "status", "key": key})
        return self

    def image_panel(self, label: str, key: str, width: int = 256, height: int = 256) -> "UtahFlux":
        self._fields[key] = None
        self._widgets.append(
            {
                "type": "image",
                "label": label,
                "key": key,
                "width": width,
                "height": height,
            }
        )
        return self

    def section(self, title: str) -> "UtahFlux":
        self._widgets.append({"type": "section", "title": title})
        return self

    def get(self, key: str) -> Any:
        if self._root and key in self._tk_refs:
            widget = self._tk_refs[key]
            if isinstance(widget, tk.Text):
                return widget.get("1.0", tk.END).strip()
            if isinstance(widget, ttk.Combobox):
                return widget.get()
            if isinstance(widget, tk.Entry):
                return widget.get()
        return self._fields.get(key)

    def set(self, key: str, value: Any) -> None:
        self._fields[key] = value
        if not self._root or key not in self._tk_refs:
            return
        widget = self._tk_refs[key]
        if isinstance(widget, tk.Text):
            widget.delete("1.0", tk.END)
            widget.insert(tk.END, str(value))
        elif isinstance(widget, ttk.Combobox):
            widget.set(str(value))
        elif isinstance(widget, tk.Label):
            widget.configure(text=str(value))
        elif isinstance(widget, tk.Canvas) and value is not None:
            self._draw_image_on_canvas(key, value)

    def _draw_image_on_canvas(self, key: str, image_source: Any) -> None:
        canvas: tk.Canvas = self._tk_refs[key]
        canvas.delete("all")
        photo = self._tensor_or_path_to_photo(image_source)
        if photo is None:
            canvas.create_text(
                10,
                20,
                anchor=tk.NW,
                text="Image preview requires Pillow or a valid image path.",
                fill="#888",
            )
            return
        self._tk_refs[f"{key}_photo"] = photo
        canvas.create_image(0, 0, anchor=tk.NW, image=photo)

    def _tensor_or_path_to_photo(self, source: Any) -> Any:
        if isinstance(source, str) and os.path.isfile(source) and _PIL_AVAILABLE:
            img = Image.open(source)
            return ImageTk.PhotoImage(img)
        if _PIL_AVAILABLE and source is not None:
            try:
                import numpy as np

                arr = np.asarray(source)
                if hasattr(source, "detach"):
                    arr = source.detach().cpu().numpy()
                if arr.ndim == 4:
                    arr = arr[0]
                if arr.ndim == 3 and arr.shape[0] in (1, 3):
                    arr = np.transpose(arr, (1, 2, 0))
                if arr.ndim == 2:
                    arr = np.stack([arr] * 3, axis=-1)
                if arr.max() <= 1.0 and arr.min() >= -1.0:
                    arr = ((arr + 1.0) * 127.5).clip(0, 255)
                elif arr.max() <= 1.0:
                    arr = (arr * 255).clip(0, 255)
                arr = arr.astype("uint8")
                if arr.shape[-1] == 1:
                    arr = arr.squeeze(-1)
                    img = Image.fromarray(arr, mode="L")
                else:
                    img = Image.fromarray(arr[:, :, :3])
                return ImageTk.PhotoImage(img)
            except Exception:
                return None
        return None

    def run(self, blocking: bool = True) -> None:
        self._root = tk.Tk()
        self._root.title(self.title)
        self._root.geometry(f"{self.width}x{self.height}")
        self._build_layout()
        if blocking:
            self._root.mainloop()

    def _build_layout(self) -> None:
        assert self._root is not None
        container = ttk.Frame(self._root, padding=12)
        container.pack(fill=tk.BOTH, expand=True)
        row = 0
        if self.intent:
            header = ttk.Label(
                container,
                text=self.intent,
                font=("Segoe UI", 11, "italic"),
                wraplength=self.width - 40,
            )
            header.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(0, 8))
            row += 1

        for spec in self._widgets:
            wtype = spec["type"]
            if wtype == "section":
                ttk.Label(container, text=spec["title"], font=("Segoe UI", 10, "bold")).grid(
                    row=row, column=0, columnspan=2, sticky=tk.W, pady=(10, 4)
                )
                row += 1
                continue
            if wtype == "text_input":
                ttk.Label(container, text=spec["label"]).grid(row=row, column=0, sticky=tk.W)
                entry = ttk.Entry(container, width=spec["width"])
                entry.insert(0, self._fields.get(spec["key"], ""))
                entry.grid(row=row, column=1, sticky=tk.EW, pady=2)
                self._tk_refs[spec["key"]] = entry
                row += 1
            elif wtype == "multiline_input":
                ttk.Label(container, text=spec["label"]).grid(row=row, column=0, sticky=tk.NW)
                text = scrolledtext.ScrolledText(container, height=spec["height"], width=60)
                text.grid(row=row, column=1, sticky=tk.EW, pady=2)
                self._tk_refs[spec["key"]] = text
                row += 1
            elif wtype == "multiline_output":
                ttk.Label(container, text=spec["label"]).grid(row=row, column=0, sticky=tk.NW)
                text = scrolledtext.ScrolledText(
                    container, height=spec["height"], width=60, state=tk.NORMAL
                )
                text.grid(row=row, column=1, sticky=tk.NSEW, pady=2)
                self._tk_refs[spec["key"]] = text
                row += 1
            elif wtype == "dropdown":
                ttk.Label(container, text=spec["label"]).grid(row=row, column=0, sticky=tk.W)
                combo = ttk.Combobox(container, values=spec["options"], state="readonly")
                combo.set(self._fields.get(spec["key"], spec["options"][0]))
                combo.grid(row=row, column=1, sticky=tk.EW, pady=2)
                self._tk_refs[spec["key"]] = combo
                row += 1
            elif wtype == "button":

                def make_handler(callback: Callable[["UtahFlux"], None]) -> Callable[[], None]:
                    def handler() -> None:
                        callback(self)

                    return handler

                btn = ttk.Button(
                    container,
                    text=spec["label"],
                    command=make_handler(spec["on_click"]),
                )
                btn.grid(row=row, column=1, sticky=tk.W, pady=4)
                row += 1
            elif wtype == "status":
                status = ttk.Label(container, text=self._fields.get(spec["key"], ""))
                status.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(8, 0))
                self._tk_refs[spec["key"]] = status
                row += 1
            elif wtype == "image":
                ttk.Label(container, text=spec["label"]).grid(row=row, column=0, sticky=tk.NW)
                canvas = tk.Canvas(
                    container,
                    width=spec["width"],
                    height=spec["height"],
                    bg="#1a1a2e",
                    highlightthickness=1,
                    highlightbackground="#444",
                )
                canvas.grid(row=row, column=1, sticky=tk.W, pady=4)
                self._tk_refs[spec["key"]] = canvas
                row += 1

        container.columnconfigure(1, weight=1)
        container.rowconfigure(row - 1, weight=1)

    @classmethod
    def project_manager_template(cls, workspace: str = ".") -> "UtahFlux":
        """Pre-built flux for sprint / task tracking with nexus telemetry."""
        from .core import UtahSingularityNexus
        from .stenographer import HighDensityTelemetryLogger

        nexus = UtahSingularityNexus()
        flux = cls(
            "Utah Flux — Project Manager",
            intent="Track intents, tasks, and nexus assignments in one desktop surface.",
        )
        flux.bind_nexus(nexus)
        flux.text_input("Task title", "task_title")
        flux.dropdown("Priority", "priority", ["P0", "P1", "P2", "P3"], default="P2")
        flux.multiline_input("Description / intent", "task_body", height=3)
        flux.button("Add to sprint board", lambda f: _pm_add_task(f))
        flux.multiline_output("Sprint board", "board", height=14)
        flux.status_bar()
        flux.set("board", _pm_format_board([]))
        flux._pm_tasks: List[Dict[str, str]] = []  # type: ignore[attr-defined]
        flux._telemetry = nexus.registered_components.get("stenographer")  # type: ignore[attr-defined]
        return flux

    @classmethod
    def image_generator_template(cls, latent_dim: int = 128) -> "UtahFlux":
        """Pre-built flux wrapping UtahSynthesisEngine."""
        flux = cls(
            "Utah Flux — Image Generator",
            intent="Synthesize latent images via UtahSynthesisEngine.",
            width=720,
            height=520,
        )
        flux._latent_dim = latent_dim  # type: ignore[attr-defined]
        flux._engine = None  # type: ignore[attr-defined]
        flux.text_input("Creative intent (seed label)", "intent_label", default="aurora manifold")
        flux.button("Generate batch", lambda f: _img_generate(f))
        flux.image_panel("Preview", "preview", width=320, height=320)
        flux.multiline_output("Generation log", "log", height=6)
        flux.status_bar()
        return flux

    @classmethod
    def chatbot_template(
        cls,
        title: str = "Utah Flux — Knowledge Chatbot",
        knowledge_bridge: Optional[FluxKnowledgeBridge] = None,
    ) -> "UtahFlux":
        flux = cls(title, intent="Ask questions grounded in your configured knowledge bridge.")
        flux._bridge = knowledge_bridge or LocalKnowledgeBridge()  # type: ignore[attr-defined]
        flux.multiline_output("Conversation", "chat", height=16)
        flux.multiline_input("Your message", "message", height=3)
        flux.button("Send", lambda f: _chat_send(f))
        flux.button("Clear", lambda f: f.set("chat", ""))
        flux.status_bar()
        return flux


def _pm_format_board(tasks: List[Dict[str, str]]) -> str:
    if not tasks:
        return "(empty sprint — add a task above)"
    lines = []
    for i, task in enumerate(tasks, 1):
        lines.append(f"{i}. [{task['priority']}] {task['title']}")
        lines.append(f"   {task['body'][:120]}")
        lines.append(f"   engine → {task.get('engine', 'pending')}")
        lines.append("")
    return "\n".join(lines)


def _pm_add_task(flux: UtahFlux) -> None:
    title = flux.get("task_title") or "Untitled"
    body = flux.get("task_body") or ""
    priority = flux.get("priority") or "P2"
    nexus = flux._nexus
    engine = "GenericProcessingNode"
    if nexus is not None:
        manifest = nexus.execute_unified_multimodal_cycle({"intent": body or title, "data": []})
        engine = manifest.get("assigned_engine", engine)
    tasks: List[Dict[str, str]] = getattr(flux, "_pm_tasks", [])
    tasks.append({"title": title, "body": body, "priority": priority, "engine": engine})
    flux._pm_tasks = tasks  # type: ignore[attr-defined]
    flux.set("board", _pm_format_board(tasks))
    flux.set("status", f"Added '{title}' → {engine}")
    telemetry = getattr(flux, "_telemetry", None)
    if telemetry is not None:
        telemetry.log_vector_event("flux_pm", {"task": title, "engine": engine})


def _img_generate(flux: UtahFlux) -> None:
    import torch

    from .forge import UtahSynthesisEngine

    flux.set("status", "Synthesizing...")
    if flux._engine is None:  # type: ignore[attr-defined]
        flux._engine = UtahSynthesisEngine(  # type: ignore[attr-defined]
            latent_dim=flux._latent_dim, base_channels=32, output_channels=3  # type: ignore[attr-defined]
        )
    engine = flux._engine  # type: ignore[attr-defined]
    label = flux.get("intent_label") or "default"
    seed = abs(hash(label)) % (2**31)
    gen = torch.Generator().manual_seed(seed)
    z = torch.randn(1, flux._latent_dim, generator=gen)  # type: ignore[attr-defined]
    with torch.no_grad():
        out = engine(z)[0]
    flux.set("preview", out)
    flux.set("log", f"intent={label}\nseed={seed}\nshape={tuple(out.shape)}")
    flux.set("status", "Generation complete.")


def _chat_send(flux: UtahFlux) -> None:
    message = flux.get("message")
    if not message:
        return
    bridge: FluxKnowledgeBridge = flux._bridge  # type: ignore[attr-defined]
    flux.set("status", "Querying knowledge bridge...")
    prior = flux.get("chat") or ""
    try:
        answer = bridge.query(message)
    except Exception as exc:
        answer = f"[ERROR] {exc}"
    transcript = f"{prior}\n\nYou: {message}\n\nAssistant: {answer}\n"
    flux.set("chat", transcript.strip())
    flux.set("message", "")
    flux.set("status", "Ready.")


class OmniGlass:
    """
    Intent-driven UI projection. With ``use_flux=True`` launches a UtahFlux window
    instead of returning a placeholder hologram string.
    """

    @staticmethod
    def expose(
        *variables: Any,
        intent_description: str,
        use_flux: bool = False,
        flux_builder: Optional[Callable[[], UtahFlux]] = None,
    ) -> Union[str, UtahFlux]:
        print(f"[*] Projecting UI for Intent: '{intent_description}'")
        if use_flux or flux_builder is not None:
            flux = flux_builder() if flux_builder else UtahFlux("OmniGlass Surface", intent_description)
            if variables:
                flux.set("output", "\n".join(str(v) for v in variables))
            threading.Thread(target=flux.run, daemon=True).start()
            return flux
        return "<Dynamic_React_Hologram_Rendered />"


class UtahNotebook:
    """
    Synaptic Crucible — collect project ingredients and export a UtahFlux scaffold.
    """

    def __init__(self, project_name: str) -> None:
        self.project_name = project_name
        self.ingredients: List[str] = []
        self._terminus: str = ""
        print(f"[UTAH-OS] Synaptic Crucible Initialized: {self.project_name}")

    def dump_ingredient(self, path: str) -> None:
        print(f"[+] Assimilated: {path}")
        self.ingredients.append(path)

    def define_terminus(self, intent: str) -> None:
        print(f"[+] Terminus Locked: {intent}")
        self._terminus = intent

    def export_reality(self, output_path: Optional[str] = None) -> str:
        """
        Emit a runnable UtahFlux Python scaffold. When ``output_path`` is set, writes the file.
        """
        scaffold = self._build_flux_scaffold()
        print("[*] Teleological Compilation Complete. UtahFlux scaffold ready.")
        if output_path:
            with open(output_path, "w", encoding="utf-8") as handle:
                handle.write(scaffold)
            print(f"[*] Written: {output_path}")
        return scaffold

    def _build_flux_scaffold(self) -> str:
        ingredients_repr = repr(self.ingredients)
        terminus = self._terminus.replace('"', '\\"')
        return f'''"""Auto-generated by UtahNotebook: {self.project_name}"""
from utah import LocalKnowledgeBridge, UtahFlux, UtahNotebook

nb = UtahNotebook("{self.project_name}")
for path in {ingredients_repr}:
    nb.dump_ingredient(path)

flux = UtahFlux.chatbot_template(
    title="{self.project_name}",
    knowledge_bridge=LocalKnowledgeBridge(workspace_root="."),
)
flux.intent = "{terminus}"
flux.run()
'''


# Public alias for docs referencing Utah-Flux
Utah_Flux = UtahFlux
