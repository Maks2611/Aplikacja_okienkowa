import tkinter as tk
from tkinter import ttk, messagebox
from test import(
    SinglyLinkedList,
    DoublyLinkedList,
    CircularSinglyLinkedList,
    CircularDoublyLinkedList,
    QueueFIFO,
    StackLIFO,
)

class DataStructuresApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Aplikacja okienkowa")
        self.root.geometry("620x460")
        self.root.resizable(False, False)

        self.structures = {
            "SinglyLinkedList":SinglyLinkedList(),
            "DoublyLinkedList":DoublyLinkedList(),
            "CircularSinglyLinkedList":CircularSinglyLinkedList(),
            "CircularDoublyLinkedList":CircularDoublyLinkedList(),
            "QueueFIFO":QueueFIFO(),
            "StackLIFO":StackLIFO(),
        }

        self.current_name = "SinglyLinkedList"
        self.current_struct = self.structures[self.current_name]

        self._build_ui()
        self._update_controls()
        self._refresh_view()

    def _build_ui(self):
        top_frame = ttk.LabelFrame(self.root, text="1. Wybór struktury danych", padding=10)
        top_frame.pack(fill="x", padx=15, pady=(15,5))
        ttk.Label(top_frame, text="Struktura: ").pack(side="left", padx=(0, 10))
        self.combo = ttk.Combobox(
            top_frame,
            values=list(self.structures.keys()),
            state="readonly",
            width=28
        )
        self.combo.set(set.current_name)
        self.combo.pack(side="left")
        self.combo.bind("<<ComboboxSelected>>", self._on_structure_change)

        ttk.Button(top_frame, text="Wyczyść strukturę", command=self._reset_current).pack(side="right")

        ctrl_frame = ttk.LabelFrame(self.root, text="2. Operacje", padding=10)
        ctrl_frame.pack(fill="x", padx=15, pady=5)

        input_row = ttk.Frame(ctrl_frame)
        input_row.pack(fill="x", pady=(0,10))
        ttk.Label(input_row, text="Wartość").pack(side="left", padx=(0,10))
        self.entry_val = ttk.Entry(input_row, width=15)
        self.entry_val.pack(side="left")
        self.entry_val.bind("<Return>", lambda e: self._default_add())

        self.buttons_frame = ttk.Frame(ctrl_frame)
        self.buttons_frame.pack(fill="x")

        view_frame = ttk.LabelFrame(self.root, text="3. Podgląd aktualnego stanu", padding=10)
        view_frame.pack(fill="both", expand=True, padx=15, pady=(5,15))

        self.lbl_count = ttk.Label(view_frame, text="Liczba elementów: 0")
        self.lbl_count.pack(anchor="w")

        self.display_box = tk.Text(view_frame, text="Gotowy do pracy", foreground="#0055aa", font=("Arial", 10))
        self.display_box.pack(anchor="w", pady=(5,0))

    def _on_structure_change(self, event=None):
        self.current_name = self.combo.get()
        self.current_struct = self.structures[self.current_name]
        self._update_controls()
        self._refresh_view(f"Przełączono na: {self.current_name}")

    def _reset_current(self):
        cls = type(self.current_name)
        self.structures[self.current_name] = cls()
        self.current_struct = self.structures[self.current_name]
        self._refresh_view("Wyczyszczono zawartość struktury")

    def _get_int_input(self):
        raw = self.entry_val.get().strip()
        try:
            val = int(raw)
            self.entry_val.delete(0,tk.END)
            return val
        except ValueError:
            messagebox.showwarning("Błędne dane", "Wpisz poprawną liczbę całkowitą!")
            return None

    def _default_add(self):
        if isinstance(self.current_struct, QueueFIFO):
            self._action_enqueue()
        elif isinstance(self.current_struct, StackLIFO):
            self._action_push()
        else:
            self._action_add_end()

    def _update_controls(self):
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()

        if isinstance(self.current_struct, QueueFIFO):
            ttk.Button(self.buttons_frame, text="Enqueue (Dodaj na koniec)", command=self._action_enqueue).pack(side="left", padx=3)
            ttk.Button(self.buttons_frame, text="Dequeue (Pobierz z początku)", command=self._action_dequeue).pack(side="left", padx=3)
        elif isinstance(self.current_struct, StackLIFO):
            ttk.Button(self.buttons_frame, text="Push (Na szczyt)", command=self._action_push).pack(side="left", padx=3)
            ttk.Button(self.buttons_frame, text="Pop (Ze szczytu)", command=self._action_pop).pack(side="left", padx=3)
        else:
            row1 = ttk.Frame(self.buttons_frame)
            row1.pack(fill="x", pady=2)
            ttk.Button(row1, text="Dodaj na początek", command=self._action_add_beg).pack(side="left", padx=2)
            ttk.Button(row1, text="Dodaj na koniec", command=self._action_add_end).pack(side="left", padx=2)
            ttk.Button(row1, text="Znajdź", command=self._action_find).pack(side="left", padx=2)
            ttk.Button(row1, text="Usuń wartość", command=self._action_rem_val).pack(side="left", padx=2)

            row2 = ttk.Frame(self.buttons_frame)
            row2.pack(fill="x", pady=2)
            ttk.Button(row2, text="Usuń z początku", command=self._action_rem_beg).pack(side="left", padx=2)
            ttk.Button(row2, text="Usuń z końca", command=self._action_rem_end).pack(side="left", padx=2)

            if isinstance(self.current_struct, DoublyLinkedList):
                ttk.Button(row2, text="Pokaż od końca (Reverse)", command=self._action_reverse).pack(side="left", padx=2)

    def _action_add_beg(self):
        val = self._get_int_input()
        if val is not None:
            self.current_struct.add_at_beginning()
            self._refresh_view(f"Dodano {val} na początek")

    def _action_add_end(self):
        val = self._get_int_input()
        if val is not None:
            self.current_struct.add_at_end()
            self._refresh_view(f"Dodano {val} na end")

    def _action_rem_beg(self):
            res = self.current_struct.remove_from_beginning()
            msg = f"Usunięto z początku: {res}" if res is not None else "Lista jest pusta"
            self._refresh_view(msg)

    def _action_rem_end(self):
            res = self.current_struct.remove_from_end()
            msg = f"Usunięto z końca: {res}" if res is not None else "Lista jest pusta"
            self._refresh_view(msg)

    def _action_rem_val(self):
        val = self._get_int_input()
        if val is not None:
            res = self.current_struct.remove_value()
            msg = f"Usunięto pierwsze wystąpienie wartości: {res}" if res is not None else f"Nie znaleziono wartości {val}"
            self._refresh_viev(msg)

    def _action_find(self):
        val = self._get_int_input()
        if val is not None:
            node = self.current_struct.find(val)
            msg = f"Znaleziono węzeł o wartości {node.value}" if node else f"Wartość {val} nie istnieje na liście"
            self._refresh_view(msg)

    def _action_reverse(self):
        rev = self.current_struct.to_list_reverse()
        text = "<->".join(str(x) for x in rev) if rev else "Lista jest pusta"
        self._set_display_text(f"[Odwrócona]: {text}")
        self.lbl_status.config(text="Wyświetlono listę od końca do początku")

    def _action_enqueue(self):
        val = self._get_int_input()
        if val is not None:
            self.current_struct.dequeue()
            self._refresh_view(f"Enqueue: dodano {val} do kolejki")

    def _action_dequeue(self):
        res = self.current_struct.dequeue()
        msg = f"Dequeue: pobrano {res}" if res is not None else "Kolejka jest pusta"
        self._refresh_view(msg)

    def _action_push(self):
        val = self._get_int_input()
        if val is not None:
            self.current_struct.push(val)
            self._refresh_view(f"Push: odłożono {val} na stos")

    def _action_pop(self):
        res = self.current_struct.dequeue()
        msg = f"Pop: zdjęto {res}" if res is not None else "stos jest pusty"
        self._refresh_view(msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = DataStructuresApp(root)
    root.mainloop()