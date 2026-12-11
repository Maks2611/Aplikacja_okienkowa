import tkinter as tk
from tkinter import ttk, messagebox
from test import (
    SinglyLinkedList, DoublyLinkedList,
    CircularSinglyLinkedList, CircularDoublyLinkedList,
    QueueFIFO, StackLIFO
)

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Struktury danych")
        self.structs = {
            "SinglyLinkedList": SinglyLinkedList(),
            "DoublyLinkedList": DoublyLinkedList(),
            "CircularSinglyLinkedList": CircularSinglyLinkedList(),
            "CircularDoublyLinkedList": CircularDoublyLinkedList(),
            "QueueFIFO": QueueFIFO(),
            "StackLIFO": StackLIFO(),
        }

        top = tk.Frame(root, pady=8)
        top.pack()
        self.combo = ttk.Combobox(top, values=list(self.structs.keys()), state="readonly", width=24)
        self.combo.current(0)
        self.combo.pack(side="left", padx=5)
        self.combo.bind("<<ComboboxSelected>>", lambda e: self.build_buttons())

        self.entry = tk.Entry(top, width=8)
        self.entry.pack(side="left", padx=5)
        tk.Button(top, text="Wyczyść", command=self.reset).pack(side="left", padx=5)

        self.btn_frame = tk.Frame(root, pady=4)
        self.btn_frame.pack()

        self.info = tk.Label(root, text="Elementy: 0", fg="blue", font=("Arial", 10, "bold"))
        self.info.pack(pady=2)

        self.canvas = tk.Canvas(root, width=640, height=130, bg="#f5f5f5")
        self.canvas.pack(padx=10, pady=10)

        self.build_buttons()

    @property
    def curr(self):
        return self.structs[self.combo.get()]

    def reset(self):
        self.structs[self.combo.get()] = type(self.curr)()
        self.build_buttons()
        self.draw("Wyczyszczono.")

    def val(self):
        try:
            v = int(self.entry.get())
            self.entry.delete(0, tk.END)
            return v
        except ValueError:
            messagebox.showwarning("Błąd", "Podaj liczbę całkowitą!")
            return None

    def run(self, fn, needs_val=False, msg="", show_return=False):
        if needs_val:
            v = self.val()
            if v is None:
                return
            res = fn(v)
        else:
            res = fn()

        status = f"{msg} -> Wynik: {res}" if show_return else msg
        self.draw(status)

    def build_buttons(self):
        for w in self.btn_frame.winfo_children():
            w.destroy()

        s = self.curr
        if isinstance(s, QueueFIFO):
            btns = [
                ("Enqueue", lambda: self.run(s.enqueue, True, "Dodano do kolejki")),
                ("Dequeue", lambda: self.run(s.dequeue, False, "Dequeue", show_return=True)),
            ]
        elif isinstance(s, StackLIFO):
            btns = [
                ("Push", lambda: self.run(s.push, True, "Odłożono na stos")),
                ("Pop", lambda: self.run(s.pop, False, "Pop", show_return=True)),
            ]
        else:
            btns = [
                ("Na początek", lambda: self.run(s.add_at_beginning, True, "Dodano na początek")),
                ("Na koniec", lambda: self.run(s.add_at_end, True, "Dodano na koniec")),
                ("Usuń początek", lambda: self.run(s.remove_from_beginning, False, "Usuń początek", show_return=True)),
                ("Usuń koniec", lambda: self.run(s.remove_from_end, False, "Usuń koniec", show_return=True)),
                ("Usuń wartość", lambda: self.run(s.remove_value, True, "Usuń wartość", show_return=True)),
                ("Znajdź", lambda: self.run(lambda x: n.value if (n := s.find(x)) else None, True, "Znajdź", show_return=True)),
                ("to_list", lambda: self.draw("Wywołano to_list()", show_list="normal")),
            ]
            if isinstance(s, DoublyLinkedList):
                btns.append(("to_list_reverse", lambda: self.draw("Wywołano to_list_reverse()", show_list="reverse")))

        for text, cmd in btns:
            tk.Button(self.btn_frame, text=text, command=cmd).pack(side="left", padx=2)
        self.draw("Gotowy")

    def draw(self, msg="", show_list=None):
        self.canvas.delete("all")
        s = self.curr

        if isinstance(s, (QueueFIFO, StackLIFO)):
            items = s._list.to_list()
        else:
            items = s.to_list_reverse() if show_list == "reverse" else s.to_list()

        list_info = f"Wynik tablicy: {items} | " if show_list else ""
        self.info.config(text=f"{list_info}Elementy: {s.count_elements()} | {msg}")

        if not items:
            self.canvas.create_text(320, 65, text="Pusto", fill="gray")
            return

        is_dbl = isinstance(s, DoublyLinkedList)
        is_circ = isinstance(s, (CircularSinglyLinkedList, CircularDoublyLinkedList))
        arrow = tk.BOTH if is_dbl else tk.LAST

        w, h, gap, x0, y = 46, 30, 28, 25, 40
        centers: list[float] = []

        for i, v in enumerate(items):
            x = x0 + i * (w + gap)
            cx = x + w / 2
            centers.append(cx)

            self.canvas.create_rectangle(x, y, x + w, y + h, fill="#e3f2fd", outline="#1976d2")
            self.canvas.create_text(cx, y + h / 2, text=str(v), font=("Consolas", 10, "bold"))

            if i == 0:
                self.canvas.create_text(cx, y - 10, text="HEAD", font=("Arial", 8, "bold"), fill="green")
            if i == len(items) - 1:
                self.canvas.create_text(cx, y - (22 if len(items) == 1 else 10), text="TAIL", font=("Arial", 8, "bold"), fill="red")

            if i < len(items) - 1:
                self.canvas.create_line(x + w, y + h / 2, x + w + gap, y + h / 2, arrow=arrow, width=2)

        if is_circ:
            by = y + h
            self.canvas.create_line(
                (centers[-1], by, centers[-1], by + 25,
                 centers[0], by + 25, centers[0], by),
                arrow=arrow, width=2, fill="red"
            )

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
