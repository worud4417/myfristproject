import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("계산기")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        self._build_display()
        self._build_buttons()

    def _build_display(self):
        frame = tk.Frame(self.root, bg="#1e1e2e", pady=10)
        frame.pack(fill="both", padx=15)

        self.expr_label = tk.Label(
            frame, text="", anchor="e", fg="#6c6f93",
            bg="#1e1e2e", font=("Segoe UI", 12), height=1
        )
        self.expr_label.pack(fill="x")

        tk.Label(
            frame, textvariable=self.display_var, anchor="e",
            fg="#cdd6f4", bg="#1e1e2e", font=("Segoe UI", 36, "bold"), height=2
        ).pack(fill="x")

    def _build_buttons(self):
        frame = tk.Frame(self.root, bg="#1e1e2e", padx=10, pady=10)
        frame.pack()

        btn_cfg = {
            "font": ("Segoe UI", 18),
            "width": 4, "height": 2,
            "bd": 0, "cursor": "hand2", "relief": "flat"
        }

        CLR  = {"bg": "#f38ba8", "fg": "#1e1e2e", "activebackground": "#eb6c8a"}
        OP   = {"bg": "#cba6f7", "fg": "#1e1e2e", "activebackground": "#b58bef"}
        EQ   = {"bg": "#a6e3a1", "fg": "#1e1e2e", "activebackground": "#84cf80"}
        NUM  = {"bg": "#313244", "fg": "#cdd6f4", "activebackground": "#45475a"}

        layout = [
            [("C", CLR, self.clear), ("±", NUM, self.toggle_sign),
             ("%", OP,  lambda: self.append("%")), ("÷", OP, lambda: self.append("/"))],
            [("7", NUM, lambda: self.append("7")), ("8", NUM, lambda: self.append("8")),
             ("9", NUM, lambda: self.append("9")), ("×", OP, lambda: self.append("*"))],
            [("4", NUM, lambda: self.append("4")), ("5", NUM, lambda: self.append("5")),
             ("6", NUM, lambda: self.append("6")), ("−", OP, lambda: self.append("-"))],
            [("1", NUM, lambda: self.append("1")), ("2", NUM, lambda: self.append("2")),
             ("3", NUM, lambda: self.append("3")), ("+", OP, lambda: self.append("+"))],
            [("0", NUM, lambda: self.append("0"), 2), (".", NUM, lambda: self.append(".")),
             ("=", EQ, self.calculate)],
        ]

        for r, row in enumerate(layout):
            col = 0
            for item in row:
                label, style, cmd = item[0], item[1], item[2]
                colspan = item[3] if len(item) > 3 else 1
                merged = {**btn_cfg, **style}
                if colspan > 1:
                    merged["width"] = merged["width"] * colspan + colspan - 1
                btn = tk.Button(frame, text=label, command=cmd, **merged)
                btn.grid(row=r, column=col, columnspan=colspan,
                         padx=4, pady=4, sticky="nsew")
                col += colspan

    def append(self, ch):
        if self.display_var.get() == "오류":
            self.clear()
        if ch in "+-*/" and self.expression and self.expression[-1] in "+-*/":
            self.expression = self.expression[:-1]
        if self.expression == "" and ch in "+-*/":
            return
        self.expression += ch
        self.expr_label.config(text=self.expression.replace("*", "×").replace("/", "÷").replace("-", "−"))
        self.display_var.set(ch)

    def clear(self):
        self.expression = ""
        self.display_var.set("0")
        self.expr_label.config(text="")

    def toggle_sign(self):
        try:
            val = float(self.display_var.get())
            val = -val
            self.display_var.set(int(val) if val == int(val) else val)
            # rebuild expression with negated last number (simple approach)
        except ValueError:
            pass

    def calculate(self):
        try:
            expr = self.expression.replace("%", "/100")
            result = eval(expr)
            self.expr_label.config(
                text=self.expression.replace("*", "×").replace("/", "÷").replace("-", "−") + " ="
            )
            result = int(result) if isinstance(result, float) and result == int(result) else result
            self.display_var.set(result)
            self.expression = str(result)
        except Exception:
            self.display_var.set("오류")
            self.expression = ""
            self.expr_label.config(text="")


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
