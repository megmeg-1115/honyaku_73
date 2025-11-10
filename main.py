import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator   # ここだけ別の翻訳機能を使う

class TranslateApp:
    def __init__(self, root):
        self.root = root
        self.root.title("翻訳アプリ")
        self.root.geometry("520x420")
        self.root.configure(bg="#e6f5ff")

        header = tk.Label(root, text="翻訳アプリ", bg="#e6f5ff", fg="#006080", font=("Meiryo", 16, "bold"))
        header.pack(pady=5)

        lang_frame = tk.Frame(root, bg="#e6f5ff")
        lang_frame.pack(pady=5)

        self.langs = {
            "日本語": "ja",
            "英語": "en",
            "韓国語": "ko",
            "中国語(簡体)": "zh-cn",
            "フィリピン語": "tl",
            "スペイン語": "es",
            "フランス語": "fr"
        }

        tk.Label(lang_frame, text="元の言語", bg="#e6f5ff").grid(row=0, column=0, padx=5)
        self.src_combo = ttk.Combobox(lang_frame, values=list(self.langs.keys()), state="readonly", width=15)
        self.src_combo.grid(row=1, column=0, padx=5)
        self.src_combo.set("日本語")

        tk.Label(lang_frame, text="→", bg="#e6f5ff", font=("Meiryo", 12)).grid(row=1, column=1, padx=5)

        tk.Label(lang_frame, text="翻訳先", bg="#e6f5ff").grid(row=0, column=2, padx=5)
        self.dest_combo = ttk.Combobox(lang_frame, values=list(self.langs.keys()), state="readonly", width=15)
        self.dest_combo.grid(row=1, column=2, padx=5)
        self.dest_combo.set("英語")

        src_frame = tk.Frame(root, bg="#e6f5ff")
        src_frame.pack(pady=5)
        tk.Label(src_frame, text="翻訳したい文", bg="#e6f5ff").pack(anchor="w")

        self.src_text = tk.Text(src_frame, height=5, width=60)
        self.src_text.pack()

        btn_frame = tk.Frame(root, bg="#e6f5ff")
        btn_frame.pack(pady=5)

        trans_btn = tk.Button(btn_frame, text="翻訳する", command=self.translate_text, bg="#008fb3", fg="white", width=12)
        trans_btn.grid(row=0, column=0, padx=5)

        swap_btn = tk.Button(btn_frame, text="↕入れ替え", command=self.swap_lang, width=8)
        swap_btn.grid(row=0, column=1, padx=5)

        clear_btn = tk.Button(btn_frame, text="クリア", command=self.clear_text, width=8)
        clear_btn.grid(row=0, column=2, padx=5)

        dest_frame = tk.Frame(root, bg="#e6f5ff")
        dest_frame.pack(pady=5)
        tk.Label(dest_frame, text="結果", bg="#e6f5ff").pack(anchor="w")

        self.dest_text = tk.Text(dest_frame, height=6, width=60, state="disabled")
        self.dest_text.pack()

    def translate_text(self):
        text = self.src_text.get("1.0", tk.END).strip()
        if not text:
            messagebox.showwarning("注意", "翻訳する文を入力してください。")
            return

        src_lang = self.langs[self.src_combo.get()]
        dest_lang = self.langs[self.dest_combo.get()]

        try:
            translated = GoogleTranslator(source=src_lang, target=dest_lang).translate(text)
            self.dest_text.config(state="normal")
            self.dest_text.delete("1.0", tk.END)
            self.dest_text.insert(tk.END, translated)
            self.dest_text.config(state="disabled")
        except Exception as e:
            messagebox.showerror("エラー", f"翻訳に失敗しました。\n{e}")

    def swap_lang(self):
        src_now = self.src_combo.get()
        dest_now = self.dest_combo.get()
        self.src_combo.set(dest_now)
        self.dest_combo.set(src_now)

        current_translated = self.dest_text.get("1.0", tk.END).strip()
        if current_translated:
            self.src_text.delete("1.0", tk.END)
            self.src_text.insert(tk.END, current_translated)

    def clear_text(self):
        self.src_text.delete("1.0", tk.END)
        self.dest_text.config(state="normal")
        self.dest_text.delete("1.0", tk.END)
        self.dest_text.config(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = TranslateApp(root)
    root.mainloop()
