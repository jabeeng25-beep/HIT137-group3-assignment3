# gui.py
import tkinter as tk
from tkinter import ttk, filedialog, scrolledtext, messagebox, simpledialog
from models import TextModel, ImageModel, run_any_model
from oop_examples import OOPExplanationMixin

# Logger mixin for multiple inheritance
class LoggerMixin:
    def log(self, msg: str):
        print(f"[APP LOG] {msg}")

class App(tk.Tk, LoggerMixin, OOPExplanationMixin):
    def __init__(self):
        super().__init__()
        self.title("HIT137 - Tkinter GUI with OOP + Hugging Face")
        self.geometry("1000x650")

        self._selected_input = None
        self._text_model = None
        self._image_model = None

        self._build_ui()
        self._show_oop_explanations()

    def _build_ui(self):
        # Top controls
        top = ttk.Frame(self)
        top.pack(fill="x", padx=8, pady=8)

        ttk.Label(top, text="Input type:").pack(side="left")
        self.input_combo = ttk.Combobox(top, values=["Text", "Image"], state="readonly")
        self.input_combo.current(0)
        self.input_combo.pack(side="left", padx=4)

        ttk.Button(top, text="Pick Input", command=self._on_select_input).pack(side="left", padx=4)
        ttk.Button(top, text="Run Model", command=self._on_run_model).pack(side="left", padx=4)
        ttk.Button(top, text="Load Models", command=self._load_default_models).pack(side="left", padx=4)

        # Middle area
        middle = ttk.Frame(self)
        middle.pack(fill="both", expand=True, padx=8, pady=8)

        # Output
        left = ttk.Frame(middle)
        left.pack(side="left", fill="both", expand=True)
        ttk.Label(left, text="Model Output:").pack(anchor="w")
        self.output_area = scrolledtext.ScrolledText(left, height=20)
        self.output_area.pack(fill="both", expand=True)

        # Right: info and OOP explanations
        right = ttk.Frame(middle, width=300)
        right.pack(side="right", fill="y")

        ttk.Label(right, text="Model Info").pack(anchor="w")
        self.model_info = scrolledtext.ScrolledText(right, height=8, width=40)
        self.model_info.pack()

        ttk.Label(right, text="OOP Explanations").pack(anchor="w", pady=(8, 0))
        self.oop_text = scrolledtext.ScrolledText(right, height=12, width=40)
        self.oop_text.pack()

    def _show_oop_explanations(self):
        explanations = self.get_oop_explanations()
        self.oop_text.delete("1.0", tk.END)
        for k, v in explanations.items():
            self.oop_text.insert(tk.END, f"{k}:\n{v}\n\n")

    def _load_default_models(self):
        self.log("Loading models...")
        self._text_model = TextModel()
        self._image_model = ImageModel()
        self._update_model_info()

    def _update_model_info(self):
        self.model_info.delete("1.0", tk.END)
        if self.input_combo.get() == "Text" and self._text_model:
            self.model_info.insert(tk.END, self._text_model.get_info())
        elif self.input_combo.get() == "Image" and self._image_model:
            self.model_info.insert(tk.END, self._image_model.get_info())
        else:
            self.model_info.insert(tk.END, "No model loaded. Click Load Models.")

    def _on_select_input(self):
        if self.input_combo.get() == "Text":
            txt = simpledialog.askstring("Input text", "Enter text:")
            self._selected_input = txt
        else:
            path = filedialog.askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp")])
            self._selected_input = path
        self.log(f"Input selected: {self._selected_input}")

    def _on_run_model(self):
        if self.input_combo.get() == "Text":
            model = self._text_model
        else:
            model = self._image_model

        if not model:
            messagebox.showwarning("No model", "Please load models first.")
            return

        if not self._selected_input:
            messagebox.showwarning("No input", "Please select input first.")
            return

        self.output_area.delete("1.0", tk.END)
        self.output_area.insert(tk.END, "Running model...\n")
        try:
            result = run_any_model(model, self._selected_input)
            self.output_area.insert(tk.END, str(result))
        except Exception as e:
            self.output_area.insert(tk.END, f"Error: {e}")
